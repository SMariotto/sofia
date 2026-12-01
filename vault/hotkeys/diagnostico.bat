@echo off
cd /d "%~dp0"
py -m pip install --quiet aiohttp keyboard pystray pillow pycaw
py hotkeys.py --diagnostico
pause
