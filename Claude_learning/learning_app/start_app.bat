@echo off
title Claude Certified Architect Learning App
cd /d "%~dp0"
echo =========================================================================
echo  Starting Claude Certified Architect Foundations Interactive Learning App
echo =========================================================================
echo.
echo Opening http://localhost:8000 in your browser...
start http://localhost:8000
python server.py 8000
pause

