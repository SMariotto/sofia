# Jogo: interface de celular (plano, nada mexido no jogo)

[S 2026-12-11 01:25] Pedido dele. Prévia: `C:\sofia\jogo_arte\interface\tela_celular_v1.png` (ainda sem OK).

## Funções hoje (lido nos scripts; não testado em celular)
- Andar, pular: padrão do Roblox, deve funcionar.
- Correr (Shift) e dash (Q), `Movimento`: sem toque.
- Bloqueio (F), `Bloqueio`: sem toque.
- Travar câmera (Alt), `CameraLock`: sem toque.
- Soco, machado, lampião na cintura: `Tool.Activated`, toque na tela dispara (inclusive sem querer).
- Galhos (`DramaVolta`): qualquer toque golpeia.
- Hotbar: toque funciona. Hotcircle: só Tab. Lampião na cintura só volta pelo hotcircle: no celular fica preso.
- Falar, pegar, abrir porta: botão no aviso (aparece "T"). Diálogo e pular fala: toque funciona.
- Minimapa zoom: toque funciona. Mochila e tecla B: desligadas.
- `VelhoAnda` bloqueia teclas e thumbstick de controle; o direcional de toque provavelmente passa (não testado).

## Plano
1. Fazer funcionar: botão grande de usar item, escudo, dash, pulo, botão do hotcircle, correr na borda do direcional, vida no canto de cima (embaixo fica o direcional).
2. Aviso sem "T" no celular, tela deitada travada, travar câmera, tirar números da barra.
3. Testar no aparelho dele (só ele consegue).

Ele tinha dito foco no PC [S 2026-12-10 23:04].

[S 2026-12-11 01:28] Prévia v2 (`jogo_arte\interface\tela_celular_v2.png`): arte do HUD e da bolsa, letra Fondamento, 3 estados (andando, lutando, roda). Sem cadeado de câmera, sem legendas, vida só quando machucado, botão grande só com item que tem ação. Sem OK ainda.

## Montado no jogo [S 2026-12-11 01:41] (ele aprovou a v2 com "Ok", 01:34)
- `ReplicatedStorage.Celular` decide se é toque; para testar no PC: atributo `TestarCelular`=true (deixado false).
- `PlayerScripts.CelularUI`: usar, defender, dash, pulo, correr na borda. Hotbar, Hotcircle, HUD, Minimapa, RelogioDia, Bloqueio, Movimento, DramaVolta, DialogoUI, ChaveFloresta, CameraLock ajustados. Tela deitada travada. Backups `*_antes_do_celular` em Arquivo_Ilha0.
- Testado com clique no modo forçado: soco, defesa, dash, pulo, lampião (pendurar e pegar na roda), machado nos galhos; PC sem mudança.
- Não testado: aparelho real, correr na borda, multitoque, aviso "Segure" na posição final (billboard não sai na captura), conversa.
- Place NÃO salvo.
