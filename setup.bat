@echo off
title Screen Question Bot – Setup
echo ============================================
echo   Screen Question Bot – Setup
echo ============================================
echo.

echo [1/2] Installing Python packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: pip install failed. Make sure Python is installed and in PATH.
    pause
    exit /b 1
)

echo.
echo [2/2] Tesseract OCR
echo -----------------------------------------------
echo Tesseract is NOT installed by pip.
echo Please download and install it from:
echo   https://github.com/UB-Mannheim/tesseract/wiki
echo.
echo Default install path:  C:\Program Files\Tesseract-OCR\tesseract.exe
echo This path is already set in config.py.
echo (If you install to a different folder, update TESSERACT_CMD in config.py)
echo -----------------------------------------------
echo.
echo After installing Tesseract, open config.py and add your API key(s).
echo Then run  run.bat  to start the bot.
echo.
pause
