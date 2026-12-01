# Configura a camera do celular para subir junto com o Windows.
# 1) descobre onde o OBS esta instalado (de preferencia com o OBS aberto agora)
# 2) cria um atalho na pasta Inicializar do Windows que roda inicio-windows.bat
$pasta = Split-Path -Parent $MyInvocation.MyCommand.Path
$obs = $null
$p = Get-Process obs64 -ErrorAction SilentlyContinue | Select-Object -First 1
if ($p) { $obs = $p.Path }
if (-not $obs) {
  $cands = @("$env:ProgramFiles\obs-studio\bin\64bit\obs64.exe",
             "${env:ProgramFiles(x86)}\obs-studio\bin\64bit\obs64.exe",
             "${env:ProgramFiles(x86)}\Steam\steamapps\common\OBS Studio\bin\64bit\obs64.exe")
  foreach ($c in $cands) { if (Test-Path $c) { $obs = $c; break } }
}
if ($obs) {
  Set-Content -Path (Join-Path $pasta 'obs-caminho.txt') -Value $obs -Encoding ASCII
  Write-Host "OBS encontrado: $obs"
} else {
  Write-Host "OBS NAO encontrado. Abra o OBS e rode este arquivo de novo (sem o OBS, so o servidor e o Hotkeys sobem com o Windows)."
}
$startup = [Environment]::GetFolderPath('Startup')
$ws = New-Object -ComObject WScript.Shell
$lnk = $ws.CreateShortcut((Join-Path $startup 'Camera do celular.lnk'))
$lnk.TargetPath = Join-Path $pasta 'inicio-windows.bat'
$lnk.WorkingDirectory = $pasta
$lnk.WindowStyle = 7
$lnk.Save()
Write-Host "Atalho criado em: $startup"
Write-Host "Para desfazer, apague 'Camera do celular' dessa pasta (Win+R, shell:startup)."
