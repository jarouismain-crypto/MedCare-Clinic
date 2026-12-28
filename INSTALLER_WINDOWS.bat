@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ==============================================
echo   Installation de MedCare Clinic
echo ==============================================

where python >nul 2>nul
if errorlevel 1 (
  echo Python n'est pas installe ou n'est pas dans le PATH.
  echo Installez Python puis relancez ce fichier.
  pause
  exit /b 1
)

if not exist "venv\Scripts\python.exe" (
  echo Creation de l'environnement virtuel...
  python -m venv venv
  if errorlevel 1 goto :error
)

echo Installation des dependances...
"venv\Scripts\python.exe" -m pip install --upgrade pip
"venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo Preparation de la base de donnees...
"venv\Scripts\python.exe" manage.py migrate
if errorlevel 1 goto :error
"venv\Scripts\python.exe" manage.py seed_demo
if errorlevel 1 goto :error

echo.
echo Installation terminee avec succes.
echo Compte admin : admin / admin123
echo Lancez maintenant LANCER_MEDCARE.bat
pause
exit /b 0

:error
echo.
echo Une erreur est survenue pendant l'installation.
pause
exit /b 1
