# Lives: OBS, cenas e testes

> Tipo: projeto | Criado: 2026-11-30 | Teto: 15 KB
> Continuação de `lives.md` (marca, plano e regras estão lá).

- Status: ativo
- Onde: `C:\sofia\vault\setup-live\obs\cenas\` e `GUIA-OBS.md` na mesma pasta. OBS 33.0.1, versão Steam.

## Testes dele no OBS [S/O 2026-11-30]
- As 3 cenas animadas (abertura, intervalo, jogo) rodaram no OBS e ele aprovou ("certtinho").
- Fall Guys: o jogo ficou suave e cravado nos 60 fps (limitados por ele). A RAM chegou a 88% com jogo e OBS; a RAM é o limite real do PC.
- A energia caiu durante a gravação e o arquivo sobreviveu (MP4 híbrido).
- Configurações vistas: 1920x1080 a 60 fps; saída com x264 veryfast e 6000 Kbps.
- Webcam no canto e chat juntos atrapalhavam: ele quis separar (versão sem chat e chat em moldura própria).

## Cenas
- `jogo-animado-sem-chat.html`: webcam no canto superior direito (1490,30, 400x225) e plaquinha, sem chat.
- `chat-moldura.html`: moldura do chat (30,30, 380x420), para ligar só quando ele quiser.
- `camera-cheia.html` (v1) e `camera-cheia-v2.html` (final, 22301 bytes): câmera em tela cheia com raio elétrico contínuo nas bordas (branco e preto, que só trocam entre si), vermelho raro em pontos estratégicos como faíscas, e o Sapão ou a cruz do peito dele aparecendo no meio embaixo por um tempo e sumindo por trás da linha do raio. Opções por endereço: `?leve`, `?cor`, `?vermelho`, `?forcar`, `?fundo`, `?cruz`, `?inicio`.
- Pedidos dele para o raio: nunca some, extremamente parecido com a referência, tela inteira de uma vez, menos raios e mais fluido, iluminação melhor, o vermelho nunca 100% [S 2026-11-30]. Ele confirmou que a versão final funciona no OBS.
- Usei a cruz do peito do Sapão (Ordem de Cristo), não a cruz de malta de oito pontas; ele não reclamou [O 2026-11-30].

## Pendências
- Teste longo (30+ minutos) com o Fall Guys; fonte do chat do Fall Guys ainda indefinida.
- Bitrate por plataforma, regra de idade do LivePix.
- Apagar `cena-jogo-pc.*` e `cena-jogo-celular.*` só com OK dele.
