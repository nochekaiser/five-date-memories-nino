# Builds the Ren'Py web export into docker/web using the local SDK.
#
# PREREQUISITE (one time): install Ren'Py's "Web platform support".
#   Open the Ren'Py launcher, select this project, click "Web", and accept the
#   prompt to download RenPyWeb. (This drops a hash-matched web/ folder into the
#   SDK; web_build refuses to run without it.)
#
# Then run this script from anywhere:
#   powershell -ExecutionPolicy Bypass -File docker\build_web.ps1

$ErrorActionPreference = "Stop"

$sdk  = "C:\Users\Noche\Documents\renpy-8.5.3-sdk"
$proj = "E:\visual novel\5 Dates with Nino Nakano"
$dest = Join-Path $proj "docker\web"

if (-not (Test-Path "$sdk\web")) {
    Write-Host "Web support not found at '$sdk\web'." -ForegroundColor Yellow
    Write-Host "Install it once via the Ren'Py launcher (project -> Web -> download RenPyWeb), then re-run." -ForegroundColor Yellow
    exit 1
}

# Clean previous output but keep the directory + placeholder.
if (Test-Path $dest) {
    Get-ChildItem $dest -Force | Where-Object { $_.Name -ne "PLACEHOLDER.txt" } | Remove-Item -Recurse -Force
} else {
    New-Item -ItemType Directory -Force $dest | Out-Null
}

Write-Host "Building web export -> $dest" -ForegroundColor Cyan
& "$sdk\renpy.exe" "$sdk\launcher" web_build "$proj" --dest "$dest"

if (Test-Path (Join-Path $dest "index.html")) {
    Write-Host "Done. Web export is in docker\web. Now run: docker compose up --build -d" -ForegroundColor Green
} else {
    Write-Host "Build finished but index.html is missing - check the output above." -ForegroundColor Red
    exit 1
}
