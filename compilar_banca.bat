@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0COMPILAR_E_CONFERIR.ps1"
if errorlevel 1 (
  echo A compilacao nao foi concluida. Consulte a pasta _compilacao_ indicada.
  pause
  exit /b 1
)
pause
