# Assembles a GitHub Pages-ready site in docs/ from the web export in docker/web.
#
# This build is single-threaded (no SharedArrayBuffer), so it needs NO
# cross-origin isolation and NO service-worker shim — Pages serves it directly.
# Pass -Isolate only if you later rebuild with a threaded Ren'Py that requires
# SharedArrayBuffer (then the coi-serviceworker shim is injected).
#
#   powershell -ExecutionPolicy Bypass -File tools\prepare_pages.ps1
#   powershell -ExecutionPolicy Bypass -File tools\prepare_pages.ps1 -Isolate

param([switch]$Isolate)

$ErrorActionPreference = "Stop"

$proj = "E:\visual novel\5 Dates with Nino Nakano"
$src  = Join-Path $proj "docker\web"
$dst  = Join-Path $proj "docs"
$shim = Join-Path $proj "tools\coi-serviceworker.js"

if (-not (Test-Path (Join-Path $src "index.html"))) {
    Write-Host "No web export at docker\web. Run docker\build_web.ps1 (or stage your build there) first." -ForegroundColor Yellow
    exit 1
}

# Mirror docker/web -> docs (robocopy avoids destructive Remove-Item on spaced paths).
robocopy $src $dst /MIR /XF index.html.symbols /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed ($LASTEXITCODE)" }
$global:LASTEXITCODE = 0

# Disable Jekyll (avoids it dropping files / slow builds).
[System.IO.File]::WriteAllText((Join-Path $dst ".nojekyll"), "")

if ($Isolate) {
    Copy-Item $shim (Join-Path $dst "coi-serviceworker.js") -Force
    $idx  = Join-Path $dst "index.html"
    $html = Get-Content $idx -Raw
    if ($html -notmatch "coi-serviceworker\.js") {
        $repl = '$1' + "`r`n    " + '<script src="coi-serviceworker.js"></script>'
        $html = [regex]::Replace($html, '(?i)(<head[^>]*>)', $repl)
        [System.IO.File]::WriteAllText($idx, $html, (New-Object System.Text.UTF8Encoding $false))
    }
    Write-Host "docs/ ready WITH cross-origin isolation shim." -ForegroundColor Cyan
} else {
    Write-Host "docs/ ready (no shim - single-threaded build)." -ForegroundColor Cyan
}
Write-Host "Commit docs/ and set GitHub Pages source to 'main' / '/docs'." -ForegroundColor Cyan
