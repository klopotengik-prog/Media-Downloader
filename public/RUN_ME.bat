@echo off
title Media Downloader Pro - Setup & Run
color 0A

echo ====================================================
echo     Media Downloader Pro - Windows Tool
echo ====================================================
echo.

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python tidak ditemukan!
    echo.
    echo Silakan install Python terlebih dahulu:
    echo   1. Buka https://www.python.org/downloads/
    echo   2. Download Python 3.8 atau lebih baru
    echo   3. Install dengan CENTANG "Add Python to PATH"
    echo   4. Jalankan ulang script ini
    echo.
    pause
    exit /b 1
)

echo [OK] Python ditemukan!
python --version
echo.

:: Install dependencies
echo [INFO] Menginstall dependencies...
pip install requests beautifulsoup4 lxml --quiet
if %errorlevel% neq 0 (
    echo [WARNING] Gagal install via pip, mencoba dengan pip3...
    pip3 install requests beautifulsoup4 lxml --quiet
)
echo [OK] Dependencies terinstall!
echo.

:: Run the tool
echo [INFO] Memulai Media Downloader Pro...
echo ====================================================
echo.
python media_downloader.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Terjadi kesalahan saat menjalankan tool.
    echo Pastikan Python dan dependencies sudah terinstall.
    pause
)
