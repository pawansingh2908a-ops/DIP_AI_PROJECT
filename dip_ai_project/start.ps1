# Startup script for DIP-AI Project
# Run this to start both Flask and Streamlit servers

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  DIP-AI Project Build Plan — Starting Up" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

$projectDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Install dependencies
Write-Host "`n[1/3] Installing dependencies..." -ForegroundColor Yellow
pip install -r "$projectDir\requirements.txt" --quiet

# Start Flask in background
Write-Host "`n[2/3] Starting Flask backend on http://localhost:5000 ..." -ForegroundColor Yellow
$flaskJob = Start-Job -ScriptBlock {
    param($dir)
    Set-Location $dir
    python app.py
} -ArgumentList $projectDir

# Start Streamlit
Write-Host "`n[3/3] Starting Streamlit dashboard on http://localhost:8501 ..." -ForegroundColor Yellow
Write-Host "`n✅ Both servers starting. Open your browser:" -ForegroundColor Green
Write-Host "   Flask UI:     http://localhost:5000" -ForegroundColor White
Write-Host "   Streamlit:    http://localhost:8501" -ForegroundColor White
Write-Host "`nPress Ctrl+C to stop Streamlit (Flask job runs in background)" -ForegroundColor Gray

Set-Location $projectDir
streamlit run streamlit_app.py --server.port 8501 --server.headless false
