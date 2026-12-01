@echo off
rem Sobe tudo junto com o Windows: servidor da camera, Hotkeys e (se configurado) o OBS escondido com a Camera Virtual ligada.
cd /d "%~dp0"
start "" /min pyw servidor.py
if exist "..\hotkeys\hotkeys.py" start "" /min pyw "..\hotkeys\hotkeys.py"
timeout /t 6 /nobreak >nul
if not exist obs-caminho.txt goto fim
set /p OBSEXE=<obs-caminho.txt
if not exist "%OBSEXE%" goto fim
for %%i in ("%OBSEXE%") do set OBSDIR=%%~dpi
cd /d "%OBSDIR%"
start "" "%OBSEXE%" --startvirtualcam --minimize-to-tray --disable-shutdown-check
:fim
