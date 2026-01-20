@echo off
echo ================================
echo  Social Media AI App - Startup
echo ================================

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Starting Flask backend...
start cmd /k python backend\app.py

echo.
echo Waiting for backend to start...
timeout /t 5 > nul

echo.
echo Opening frontend...
start frontend\index.html

echo.
echo --------------------------------
echo IMPORTANT:
echo Make sure Google Colab is RUNNING
echo for image generation.
echo --------------------------------

pause
