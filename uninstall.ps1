$ErrorActionPreference = 'Stop'
$dir = Join-Path $env:LOCALAPPDATA 'FlutterTurbo\bin'
foreach ($name in @('flutter-turbo.cmd','flutter-turbo.py')) { $p = Join-Path $dir $name; if (Test-Path -LiteralPath $p) { Remove-Item -LiteralPath $p } }
$userPath = [Environment]::GetEnvironmentVariable('Path','User')
[Environment]::SetEnvironmentVariable('Path', (($userPath -split ';' | Where-Object { $_ -and $_ -ne $dir }) -join ';'),'User')
Write-Host 'Removed launcher and executable; local history and settings retained.'
