# Câmera do celular (substitui o Iriun Webcam)

> Tipo: projeto | Criado: 2026-11-30 | Teto: 15 KB

- Status: ativo, versão 1.7 (30/11/2026); sem mudança de versão depois
- O que é: o Moto G22 antigo, colado no monitor, vira câmera, microfone e painel de controle do PC. Imagem e som vão do Chrome do celular ao OBS por WebRTC, passando por um servidor no PC. [S 2026-11-30]
- Onde: `C:\sofia\vault\camera-celular\` (`servidor.py`, `iniciar.bat`, `web\celular.html`, `obs.html`, `painel.html`, `inicio-windows.bat`, `instalar-inicio.*`, `LEIA-ME.md`).
- Painel no PC: `http://localhost:8765/painel` (liga a câmera, muta, câmera preta, luz branca, trocar câmera, qualidade, fps, flash, ajustes de exposição e cor, filtros, CPU/RAM/disco).
- Filtros de imagem (pele, ruído, brilho, contraste, saturação, nitidez) rodam no PC, na página do OBS (WebGL), não no celular. [O 2026-11-30]
- Início com o Windows: `instalar-inicio.bat` criou o atalho "Camera do celular" na pasta Inicializar; sobe servidor, Hotkeys e o OBS (Steam) escondido com a Câmera Virtual. O celular abre a câmera sozinho com `/celular?auto=1`.

## Testado por ele no equipamento real
- Câmera e microfone no OBS (gravação de 24 s, 1080p60, às 20:55); imagem escura e com grão, áudio baixo porque ele estava quieto [O 2026-11-30].
- Passou do bloqueio do Chrome pela flag "Insecure origins treated as secure" [S 2026-11-30].
- O G22 aceita no Chrome: exposureMode, whiteBalanceMode, focusMode, exposureCompensation, exposureTime, iso, colorTemperature, zoom, focusDistance [S 2026-11-30].
- Painel do PC funcionando depois de recarregar a página do celular e a fonte do OBS ("perfeito") [S 2026-11-30].

## Ainda não testado por ele
Filtros de pele e ruído no OBS, câmera traseira com flash (ele acha que "melhora tudo"), `?auto=1`. Início com o Windows: em 02/12 ele reiniciou o PC e o OBS abriu sozinho "certinho"; o resto (Hotkeys, servidor) não foi dito [S 2026-12-02].

## Decisões dele [S 2026-11-30]
- Sem botões de som e sem controle do OBS pelo painel ("tira isso de botões extras").
- Filtros antes dos botões extras; caminho A (OBS escondido) para a câmera virtual.
- Aprovou apagar `atalho.py` (feito antes do projeto Hotkeys); falta apagar, sem ferramenta na sessão.

- O servidor usa a porta 8765. Se ficar aberto de um dia para o outro, abrir de novo dá `WinError 10048` (porta ocupada): fechar a janela antiga ou achar o PID com `netstat -ano | findstr 8765` e `taskkill /PID <n> /F` (conferir que é `python.exe`). Em 03/12 aconteceu [S 2026-12-03]. Oferecido: o `servidor.py` avisar "já está rodando" em vez de quebrar; ainda não feito.

## Limites
- A Câmera Virtual do OBS leva só o vídeo: o microfone do celular não aparece no Discord e no Meet (precisaria de VB-Cable) [O 2026-11-30].
- A GPU do PC não aparece no painel; a tela cheia do celular não dá para acionar pelo PC.
- Depois de atualizar arquivos: reiniciar o `iniciar.bat`, recarregar a página do celular e "Atualizar cache da página atual" na fonte do OBS.

## Próximo passo
Conferir ícone do Hotkeys e "OBS Virtual Camera" no Discord; decidir se faço o `servidor.py` avisar quando a porta já está em uso.
