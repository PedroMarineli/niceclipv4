# NiceClip v4.2 PowerShell E2E Runner Helper
$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$RepoRoot = Split-Path -Parent (Split-Path -Parent $ScriptDir)

$PythonExe = "python"
if (Test-Path "C:\Users\pedro\.local\bin\python.exe") {
    $PythonExe = "C:\Users\pedro\.local\bin\python.exe"
}

& $PythonExe "$ScriptDir\run_all.py" $args
exit $LASTEXITCODE
