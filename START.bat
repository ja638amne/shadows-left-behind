@echo off
setlocal
if not exist "%~dp0runtime\python.exe" (
  echo Please extract the entire ZIP before running START.bat.
  pause
  exit /b 1
)
"%~dp0runtime\python.exe" -I "%~dp0launch.py" %*
if errorlevel 1 (
  echo Launch failed. Review the message above. This package requires 64-bit Windows.
  pause
  exit /b 1
)
