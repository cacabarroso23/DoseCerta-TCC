@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0COMPILAR_E_CONFERIR.ps1"
if errorlevel 1 (
  echo A verificacao encontrou pendencias. Consulte a mensagem acima.
  pause
  exit /b 1
)
pause
