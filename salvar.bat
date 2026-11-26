@echo off
REM ============================================================
REM  Sofia - salvar.bat
REM  Salva o cerebro da Sofia (C:\sofia) no git e manda para o GitHub.
REM  Dois cliques e pronto. Nao apaga nada.
REM ============================================================
title Sofia - salvando
cd /d C:\sofia || (echo [Sofia] Pasta C:\sofia nao encontrada. & pause & exit /b 1)

where git >nul 2>nul
if errorlevel 1 (
  echo [Sofia] O Git nao esta instalado neste PC.
  echo         Instale em https://git-scm.com/download/win e rode de novo.
  pause
  exit /b 1
)

REM A pasta foi criada como administrador: libera o git para usa-la.
git config --global --get-all safe.directory 2>nul | findstr /i /x /c:"C:/sofia" >nul
if errorlevel 1 git config --global --add safe.directory C:/sofia

if not exist .git (
  git init >nul
  git symbolic-ref HEAD refs/heads/main
  echo [Sofia] Repositorio criado em C:\sofia.
)

REM Nome do autor: usa o do git; se nao houver, usa Samuel so neste repositorio.
git config user.name >nul 2>nul
if errorlevel 1 git config user.name "Samuel"
git config user.email >nul 2>nul
if errorlevel 1 git config user.email "samuel@sofia.local"

git add -A
git diff --cached --quiet
if errorlevel 1 (
  git commit -q -m "Sofia: salvo em %date% %time%"
  echo [Sofia] Salvo no git local.
) else (
  echo [Sofia] Nada novo para salvar no git local.
)

git remote get-url origin >nul 2>nul
if errorlevel 1 git remote add origin https://github.com/SMariotto/sofia.git

echo [Sofia] Enviando para o GitHub (SMariotto/sofia)...
git push -u origin main
if errorlevel 1 (
  REM Repositorio criado no GitHub com README: junta o historico de la e tenta de novo.
  git fetch origin >nul 2>nul
  git rev-parse --verify -q origin/main >nul
  if not errorlevel 1 (
    git merge origin/main --allow-unrelated-histories -m "Sofia: junta com o GitHub" >nul 2>nul || git merge --abort >nul 2>nul
    git push -u origin main
  )
)
if errorlevel 1 (
  echo.
  echo [Sofia] Nao consegui enviar para o GitHub. O que foi salvo no PC continua salvo.
  echo         Se pediu login, entre na sua conta e rode de novo.
  pause
  exit /b 1
)
echo.
echo [Sofia] Tudo salvo no PC e no GitHub.
pause
