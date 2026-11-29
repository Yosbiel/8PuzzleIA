@echo off
cd /d "%~dp0"
py -3.11 -m pip install --no-index --find-links=paquetes -r requirements.txt
if errorlevel 1 (
  echo No se pudieron instalar los paquetes. Comprueba la carpeta paquetes.
  pause
  exit /b 1
)
echo Instalacion completada.
pause
