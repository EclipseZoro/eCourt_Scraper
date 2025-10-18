@echo off
echo ================================================
echo eCourts Scraper - Setup Script
echo ================================================
echo.

echo [1/3] Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)
echo.

echo [2/3] Installing required packages...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install packages
    pause
    exit /b 1
)
echo.

echo [3/3] Creating output directory...
if not exist "ecourts_output" mkdir ecourts_output
echo.

echo ================================================
echo Setup completed successfully!
echo ================================================
echo.
echo Usage examples:
echo   python ecourts_scraper.py --cnr MHAU019999992015 --today
echo   python ecourts_scraper.py --help
echo   python api_server.py
echo.
echo To run tests:
echo   python test_scraper.py
echo.
pause
