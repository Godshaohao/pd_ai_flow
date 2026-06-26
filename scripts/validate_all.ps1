$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$candidates = @(
  (Join-Path $env:USERPROFILE ".cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe"),
  "python3",
  "python"
)
$python = $null
foreach ($candidate in $candidates) {
  if ($candidate -match "\\") {
    if (Test-Path -LiteralPath $candidate) { $python = $candidate; break }
  } else {
    $cmd = Get-Command $candidate -ErrorAction SilentlyContinue
    if ($cmd) { $python = $cmd.Source; break }
  }
}
if (-not $python) { throw "Python not found. Install Python or use the Codex bundled runtime." }
& $python (Join-Path $repoRoot "validators\validate_all.py")
exit $LASTEXITCODE
