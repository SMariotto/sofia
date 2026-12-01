@echo off
cd /d "%~dp0"
py -m pip install --quiet aiohttp keyboard pystray pillow pycaw
start "" pyw hotkeys.py
echo Hotkeys aberto (icone na bandeja, perto do relogio). Pode fechar esta janela.
timeout /t 4 >nul
