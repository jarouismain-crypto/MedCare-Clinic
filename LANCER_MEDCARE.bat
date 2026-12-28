@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
  echo Le projet n'est pas encore installe.
  echo Lancez d'abord INSTALLER_WINDOWS.bat
  pause
  exit /b 1
)

start "" http://127.0.0.1:8000/
echo MedCare demarre sur http://127.0.0.1:8000/
echo Pour arreter le serveur, utilisez CTRL+C.
"venv\Scripts\python.exe" manage.py runserver
pause
