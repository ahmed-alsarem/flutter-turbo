$ErrorActionPreference = 'Stop'
$py = Get-Command py.exe -ErrorAction SilentlyContinue
if ($py) { & $py.Source -3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)' }
else { $py = Get-Command python.exe -ErrorAction Stop; & $py.Source -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)' }
if ($LASTEXITCODE -ne 0) { throw 'Python 3.9+ is required.' }
$dir = Join-Path $env:LOCALAPPDATA 'FlutterTurbo\bin'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'flutter-turbo') -Destination (Join-Path $dir 'flutter-turbo.py') -Force
$launcher = if ($py.Name -eq 'py.exe') { '@"'+$py.Source+'" -3 "%~dp0flutter-turbo.py" %*' } else { '@"'+$py.Source+'" "%~dp0flutter-turbo.py" %*' }
Set-Content -LiteralPath (Join-Path $dir 'flutter-turbo.cmd') -Value $launcher -Encoding Default
$userPath = [Environment]::GetEnvironmentVariable('Path','User')
if (($userPath -split ';') -notcontains $dir) { [Environment]::SetEnvironmentVariable('Path', (([string]$userPath).TrimEnd(';')+';'+$dir).TrimStart(';'),'User') }
$env:Path = "$dir;$env:Path"
& (Join-Path $dir 'flutter-turbo.cmd') --version
if ($LASTEXITCODE -ne 0) { throw 'Installation check failed.' }
Write-Host 'Installed for current user. Open a new terminal to use flutter-turbo.' -ForegroundColor Green
