@echo off
cd /d "%~dp0"
py -m pip install --quiet aiohttp psutil keyboard pystray pillow
start "" pyw atalho.py
py servidor.py
pause
