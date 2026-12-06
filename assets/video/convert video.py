# ============================================
# MOV → MP4 WEB CONVERTER
# Odufa Studio Website
# ============================================

$videoFolder = "C:\Users\HAMAKUDE\Downloads\website\assets\video"

# Check that the folder exists
if (-not (Test-Path $videoFolder)) {
    Write-Host "ERROR: Video folder not found:" -ForegroundColor Red
    Write-Host $videoFolder
    exit
}

# Check that FFmpeg is installed
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: FFmpeg is not installed or not available in PATH." -ForegroundColor Red
    Write-Host "Install FFmpeg first, then reopen PowerShell."
    exit
}

# Find all MOV files
$videos = Get-ChildItem -Path $videoFolder -File |
    Where-Object { $_.Extension -match "\.mov$" }

if ($videos.Count -eq 0) {
    Write-Host "No MOV files found in:" -ForegroundColor Yellow
    Write-Host $videoFolder
    exit
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "        ODUFA STUDIO VIDEO CONVERTER" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

foreach ($video in $videos) {

    $outputFile = Join-Path `
        $video.DirectoryName `
        ($video.BaseName + ".mp4")

    Write-Host "Processing:" -ForegroundColor White
    Write-Host $video.Name -ForegroundColor Cyan

    # Skip if MP4 already exists
    if (Test-Path $outputFile) {
        Write-Host "MP4 already exists. Skipping..." -ForegroundColor Yellow
        Write-Host ""
        continue
    }

    Write-Host "Converting..." -ForegroundColor Gray

    & ffmpeg `
        -i $video.FullName `
        -c:v libx264 `
        -crf 23 `
        -preset medium `
        -c:a aac `
        -b:a 128k `
        -movflags +faststart `
        $outputFile

    if ($LASTEXITCODE -eq 0) {
        Write-Host "SUCCESS:" -ForegroundColor Green
        Write-Host $outputFile -ForegroundColor Green
    }
    else {
        Write-Host "FAILED:" -ForegroundColor Red
        Write-Host $video.Name -ForegroundColor Red
    }

    Write-Host ""
}

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Conversion complete." -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan