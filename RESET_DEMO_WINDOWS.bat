@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "venv\Scripts\python.exe" (
  echo Lancez d'abord INSTALLER_WINDOWS.bat
  pause
  exit /b 1
)
if exist db.sqlite3 del /q db.sqlite3
"venv\Scripts\python.exe" manage.py migrate
"venv\Scripts\python.exe" manage.py seed_demo
echo Base de demonstration reinitialisee.
pause
