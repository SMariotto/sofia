@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File instalar-inicio.ps1
pause
