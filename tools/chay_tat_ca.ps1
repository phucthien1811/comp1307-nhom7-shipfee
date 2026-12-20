# chay_tat_ca.ps1 – chạy toàn bộ kiểm thử ShipFee trên Windows, ghi kết quả vào thư mục reports\
# Cách chạy (PowerShell, tại thư mục gốc của kho):  powershell -ExecutionPolicy Bypass -File tools\chay_tat_ca.ps1
$ErrorActionPreference = 'Continue'
$Goc = Split-Path $PSScriptRoot -Parent
Set-Location $Goc
New-Item -ItemType Directory -Force -Path reports | Out-Null
$ver = (Select-String -Path app\__init__.py -Pattern '__version__ = "(.+)"').Matches[0].Groups[1].Value
Write-Host "== ShipFee v$ver ==" -ForegroundColor Cyan

if (-not (Test-Path .venv)) { python -m venv .venv }
$py = Join-Path $Goc '.venv\Scripts\python.exe'
& $py -m pip install -q -r requirements-dev.txt

Write-Host "`n== 1. Kiểm thử đơn vị (pytest + coverage) ==" -ForegroundColor Yellow
& $py -m pytest --cov=app --cov-branch --cov-report=term --cov-report=html:reports/htmlcov --junitxml=reports/unit-junit.xml 2>&1 |
    ForEach-Object { "$_" } | Tee-Object -FilePath "reports\pytest_v$ver.txt"

Write-Host "`n== 2. Kiểm thử API (Newman) ==" -ForegroundColor Yellow
$env:SHIPFEE_ENV = 'test'
$env:SHIPFEE_DB = Join-Path $Goc 'reports\api-test.db'
if (Test-Path $env:SHIPFEE_DB) { Remove-Item $env:SHIPFEE_DB }
$uv = Start-Process -FilePath $py -ArgumentList '-m', 'uvicorn', 'app.main:app', '--port', '8000' -PassThru -WindowStyle Hidden
for ($i = 0; $i -lt 30; $i++) { try { Invoke-RestMethod http://127.0.0.1:8000/api/health | Out-Null; break } catch { Start-Sleep 1 } }
& npx --yes -p newman -p newman-reporter-htmlextra newman run tests/api/shipfee.postman_collection.json `
    -e tests/api/local.postman_environment.json --reporters cli,htmlextra --reporter-htmlextra-export "reports/newman_v$ver.html" 2>&1 |
    ForEach-Object { "$_" } | Tee-Object -FilePath "reports\newman_v$ver.txt"
Stop-Process -Id $uv.Id -Force
Remove-Item Env:SHIPFEE_ENV, Env:SHIPFEE_DB

Write-Host "`n== 3. Thực thi 64 ca kiểm thử hệ thống ==" -ForegroundColor Yellow
& $py tools\thuc_thi.py "v$ver" "reports\thuc_thi_v$ver.json" 2>&1 | ForEach-Object { "$_" } | Tee-Object -FilePath "reports\thuc_thi_v$ver.txt"

Write-Host "`nXONG. Kết quả trong thư mục reports\  (mở reports\htmlcov\index.html và reports\newman_v$ver.html để chụp ảnh)" -ForegroundColor Cyan
Read-Host 'Nhấn Enter để đóng'
