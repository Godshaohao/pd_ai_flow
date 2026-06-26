#!/usr/bin/env python3
"""
Pack repository text files into one JSON bundle, or restore them.

The current bundle format stores file payloads as base64 plus sha256, so restored
files are byte-identical for included files. Restore also supports the older
plain-text `items[].content` bundle used by earlier versions of this repo.
"""

from __future__ import annotations

import argparse
import base64
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import sys
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
BUNDLE_FORMAT = "engineering_agent_kernel_text_bundle"
BUNDLE_VERSION = 2
LEGACY_FORMATS = {"ic_pd_text_bundle", "engineering_agent_kernel_text_bundle"}

DEFAULT_EXCLUDES = [
    ".git/**",
    "archive/**",
    "__pycache__/**",
    "_tmp_*/**",
    "dashboard/rendered/**",
    "*.pyc",
    "*.pyo",
    "*.png",
    "*.jpg",
    "*.jpeg",
    "*.gif",
    "*.pdf",
    "*.docx",
    "*.zip",
    "*.tar",
    "*.gz",
    "ic_pd_text_bundle.json",
    "agent_kernel_text_bundle.json",
    "*_text_bundle.json",
    ".agent_control/raw/**",
    ".agent_control/logs/**",
    ".agent_control/reports/**",
    ".agent_control/full_worker_outputs/**",
]


def rel_posix(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def is_excluded(rel: str, patterns: Iterable[str]) -> bool:
    return any(fnmatch.fnmatch(rel, pattern) for pattern in patterns)


def looks_text(data: bytes) -> bool:
    if b"\x00" in data:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_entry(path: Path, root: Path, include_binary: bool) -> dict | None:
    data = path.read_bytes()
    if not include_binary and not looks_text(data):
        return None
    return {
        "path": rel_posix(path, root),
        "mode": oct(path.stat().st_mode & 0o777),
        "sha256": sha256(data),
        "encoding": "base64",
        "content": base64.b64encode(data).decode("ascii"),
    }


def iter_all_files(root: Path, exclude: list[str], include_binary: bool) -> list[dict]:
    entries: list[dict] = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = rel_posix(path, root)
        if is_excluded(rel, exclude):
            continue
        entry = file_entry(path, root, include_binary)
        if entry is not None:
            entries.append(entry)
    return entries


def iter_included_files(root: Path, includes: list[str], exclude: list[str], include_binary: bool) -> list[dict]:
    entries_by_rel: dict[str, dict] = {}
    for raw in includes:
        candidate = Path(raw)
        path = candidate.resolve() if candidate.is_absolute() else (root / candidate).resolve()
        if path != root and root not in path.parents:
            raise ValueError(f"include path is outside root: {raw}")
        if not path.exists():
            raise FileNotFoundError(f"include path not found: {raw}")
        paths = sorted(p for p in path.rglob("*") if p.is_file()) if path.is_dir() else [path]
        for item_path in paths:
            rel = rel_posix(item_path, root)
            if is_excluded(rel, exclude):
                continue
            entry = file_entry(item_path, root, include_binary)
            if entry is not None:
                entries_by_rel[rel] = entry
    return [entries_by_rel[key] for key in sorted(entries_by_rel)]


def pack(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2

    exclude = DEFAULT_EXCLUDES + list(args.exclude or [])
    try:
        entries = (
            iter_included_files(root, args.include, exclude, args.include_binary)
            if args.include
            else iter_all_files(root, exclude, args.include_binary)
        )
    except (FileNotFoundError, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 2

    bundle = {
        "format": BUNDLE_FORMAT,
        "version": BUNDLE_VERSION,
        "root_name": root.name,
        "file_count": len(entries),
        "files": entries,
    }

    if args.list:
        for item in entries:
            print(item["path"])

    output = Path(args.output).resolve()
    if output.exists() and not args.force:
        print(f"output exists, use --force: {output}", file=sys.stderr)
        return 2
    output.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"packed {len(entries)} files into {output}")
    print(f"pack command: python scripts/text_bundle.py pack {json.dumps(str(root), ensure_ascii=False)} {json.dumps(str(output), ensure_ascii=False)} -f")
    print(f"restore command: python scripts/text_bundle.py restore {json.dumps(str(output), ensure_ascii=False)} <restore_dir>")
    return 0


def safe_target(root: Path, rel: str) -> Path:
    if Path(rel).is_absolute():
        raise ValueError(f"unsafe absolute path in bundle: {rel}")
    target = (root / rel).resolve()
    root_resolved = root.resolve()
    if target != root_resolved and root_resolved not in target.parents:
        raise ValueError(f"unsafe path in bundle: {rel}")
    return target


def decode_entry(item: dict) -> bytes:
    encoding = item.get("encoding")
    if encoding == "base64":
        data = base64.b64decode(item["content"].encode("ascii"))
        expected = item.get("sha256")
        if expected and sha256(data) != expected:
            raise ValueError(f"checksum mismatch for {item.get('path', '<unknown>')}")
        return data
    if encoding in (None, "utf-8"):
        return str(item["content"]).encode("utf-8")
    raise ValueError(f"unsupported entry encoding: {encoding}")


def bundle_entries(bundle: dict) -> list[dict]:
    if bundle.get("files") is not None:
        return list(bundle.get("files", []))
    if bundle.get("items") is not None:
        return [{"path": item["path"], "encoding": "utf-8", "content": item["content"]} for item in bundle.get("items", [])]
    raise ValueError("bundle has neither files nor items")


def restore(args: argparse.Namespace) -> int:
    bundle_path = Path(args.bundle).resolve()
    output_dir = Path(args.output_dir).resolve()
    bundle = json.loads(bundle_path.read_text(encoding="utf-8"))
    if bundle.get("format") not in LEGACY_FORMATS:
        print(f"unsupported bundle format: {bundle.get('format')}", file=sys.stderr)
        return 2

    output_dir.mkdir(parents=True, exist_ok=True)
    restored = 0
    try:
        entries = bundle_entries(bundle)
        for item in entries:
            rel = item["path"]
            target = safe_target(output_dir, rel)
            if target.exists() and not args.force:
                print(f"exists, use --force: {target}", file=sys.stderr)
                return 2
            data = decode_entry(item)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if "mode" in item:
                try:
                    os.chmod(target, int(item.get("mode", "0o644"), 8))
                except OSError:
                    pass
            restored += 1
    except (KeyError, ValueError, json.JSONDecodeError) as err:
        print(str(err), file=sys.stderr)
        return 2

    print(f"restored {restored} files into {output_dir}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pack or restore an Engineering Agent Kernel text bundle.")
    sub = parser.add_subparsers(dest="command")

    p_pack = sub.add_parser("pack", help="pack a directory into one JSON bundle")
    p_pack.add_argument("root_pos", nargs="?", help="directory to pack")
    p_pack.add_argument("output_pos", nargs="?", help="bundle file")
    p_pack.add_argument("--root", default=None, help="directory to pack")
    p_pack.add_argument("-o", "--output", default=None, help="bundle file")
    p_pack.add_argument("-i", "--include", action="append", default=[], help="specific file or directory to include; repeatable")
    p_pack.add_argument("-x", "--exclude", action="append", help="extra fnmatch exclude pattern")
    p_pack.add_argument("-b", "--include-binary", action="store_true", help="include non-UTF8 files")
    p_pack.add_argument("-f", "--force", action="store_true", help="overwrite output bundle")
    p_pack.add_argument("-l", "--list", action="store_true", help="print included file paths")
    p_pack.set_defaults(func=pack)

    p_restore = sub.add_parser("restore", help="restore files from a JSON bundle")
    p_restore.add_argument("bundle_pos", nargs="?", help="bundle file from pack")
    p_restore.add_argument("output_dir_pos", nargs="?", help="restore target directory")
    p_restore.add_argument("--bundle", default=None, help="bundle file from pack")
    p_restore.add_argument("-o", "--output-dir", default=None, help="restore target directory")
    p_restore.add_argument("-f", "--force", action="store_true", help="overwrite existing files")
    p_restore.set_defaults(func=restore)
    return parser


def normalize_legacy_args(argv: list[str]) -> list[str]:
    if not argv or argv[0] not in {"pack", "restore"}:
        return ["pack", *argv]
    return argv


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(normalize_legacy_args(list(argv or sys.argv[1:])))
    if args.command == "pack":
        args.root = args.root_pos or args.root or "."
        args.output = args.output_pos or args.output or "agent_kernel_text_bundle.json"
    elif args.command == "restore":
        args.bundle = args.bundle_pos or args.bundle
        args.output_dir = args.output_dir_pos or args.output_dir
        if not args.bundle:
            parser.error("restore requires a bundle file")
        if not args.output_dir:
            parser.error("restore requires an output directory")
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
