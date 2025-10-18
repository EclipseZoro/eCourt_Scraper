@echo off
echo ================================================
echo eCourts Scraper - Quick Start Menu
echo ================================================
echo.
echo 1. Search by CNR (today)
echo 2. Search by CNR (tomorrow)
echo 3. Download today's cause list
echo 4. Start API server
echo 5. Run tests
echo 6. Show help
echo 7. Exit
echo.
set /p choice="Enter your choice (1-7): "

if "%choice%"=="1" goto cnr_today
if "%choice%"=="2" goto cnr_tomorrow
if "%choice%"=="3" goto causelist
if "%choice%"=="4" goto api_server
if "%choice%"=="5" goto tests
if "%choice%"=="6" goto help
if "%choice%"=="7" goto end

:cnr_today
set /p cnr="Enter CNR number: "
python ecourts_scraper.py --cnr %cnr% --today
pause
goto end

:cnr_tomorrow
set /p cnr="Enter CNR number: "
python ecourts_scraper.py --cnr %cnr% --tomorrow
pause
goto end

:causelist
echo.
echo Enter court details:
set /p state="State code: "
set /p district="District code: "
set /p court="Court code: "
python ecourts_scraper.py --causelist --state %state% --district %district% --court %court%
pause
goto end

:api_server
echo.
echo Starting API server on http://localhost:5000
echo Press CTRL+C to stop
python api_server.py
pause
goto end

:tests
python test_scraper.py
pause
goto end

:help
python ecourts_scraper.py --help
pause
goto end

:end
echo.
echo Thank you for using eCourts Scraper!
