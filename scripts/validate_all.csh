#!/bin/csh
set script_dir = `dirname "$0"`
set repo_root = "$script_dir/.."
set python_cmd = ""
foreach candidate ( python3 python )
  if ( "$python_cmd" == "" ) then
    which $candidate >& /dev/null
    if ( $status == 0 ) set python_cmd = $candidate
  endif
end
if ( "$python_cmd" == "" ) then
  echo "Python not found. Please load python3 before running validators."
  exit 1
endif
$python_cmd "$repo_root/validators/validate_all.py"
exit $status
