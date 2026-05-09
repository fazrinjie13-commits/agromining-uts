@echo off
title AGROMINING - Auto Runner
color 0A

echo ==========================================
echo    AGROMINING PLATFORM - AUTO RUNNER
echo ==========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python tidak ditemukan. Silahkan instal Python terlebih dahulu!
    pause
    exit
)

echo [1/3] Menginstal pustaka yang diperlukan...
echo (Ini mungkin memakan waktu beberapa menit pada percobaan pertama)
pip install -r requirements.txt --quiet

echo.
echo [2/3] Memulai server aplikasi...
echo.

:: Open browser after 2 seconds delay
start "" http://127.0.0.1:5000

echo [3/3] Server sedang berjalan!
echo ------------------------------------------
echo Alamat Website: http://127.0.0.1:5000
echo Username Admin: maritani
echo Password Admin: maritani123
echo ------------------------------------------
echo JANGAN TUTUP JENDELA INI SELAMA MENGGUNAKAN WEBSITE
echo.

python app.py
pause
