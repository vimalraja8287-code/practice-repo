@echo off
echo.
echo  AquaGuard AI — Python Backend
echo  ================================
cd /d %~dp0
pip install -r requirements.txt
echo.
echo  Starting on http://localhost:5000
echo  API Docs at http://localhost:5000/docs
echo.
uvicorn main:app --host 0.0.0.0 --port 5000 --reload
pause
