# PROTOCOLO: mensagens do Brasilero 3D

Versão do protocolo: **2** (subiu na H7: telão com chave, `lider` e `aviso`). Toda mensagem de abertura leva `versao`; se o servidor e o site estiverem em versões diferentes, o servidor responde `erro` com código `VERSAO` e a página mostra "Atualize a página".

Os tipos ficam em `packages/core/src/protocolo/` e são importados pelo servidor e pelo site. Codificação e decodificação binária têm teste de ida e volta.

---

## 1. Conexão

Um WebSocket por aparelho:

```
wss://SERVIDOR/ws
```

- Quadros de **texto** = JSON (lobby, eventos, erros, ping).
- Quadros **binários** = comandos do controle e snapshots do servidor.
- Inteiros binários em **little-endian**.
- WebSocket entrega em ordem, então texto e binário na mesma conexão nunca trocam de ordem.

A primeira mensagem de qualquer aparelho é `ola`. Sem `ola` em 5 s, o servidor fecha.

---

## 2. JSON: aparelho → servidor

| `t` | Quem manda | Campos | O que faz |
|---|---|---|---|
| `ola` | telão | `versao`, `acao: "criar"` ou `acao: "assistir"` + `sala`, `chave?` (H7) | Cria sala (vira telão principal e **mestre**, o PC) ou entra como telão extra; com a `chave` da sala (guardada no navegador do PC) entra como mestre de novo |
| `ola` | controle | `versao`, `sala`, `apelido`, `token?`, `aparelho?` (H7.2) | Entra na sala; com `token` válido, volta para o mesmo jogador. `aparelho` é o identificador que o celular sorteia e guarda (32 caracteres hexadecimais, até 64): se o aparelho foi expulso desta sala, o `ola` recebe `EXPULSO` e o fechamento 4005 |
| `lado` | controle | `lado: "casa" \| "visitante" \| "tanto"` | Escolhe o lado no lobby |
| `pronto` | controle | `valor: boolean` | Marca pronto |
| `config` | líder, telão mestre | `casa`, `visitante` (ids de times), `modo: "campo" \| "arena"`, `n: 3 \| 4 \| 5`, `duracao: 2 \| 4 \| 6 \| 8`, `dificuldade: "facil" \| "medio" \| "dificil"`, `faltas: boolean` | Muda a configuração (servidor valida cada campo) |
| `comecar` | líder, telão mestre | nada | Começa a partida |
| `revanche` | líder, telão mestre | nada | Mesma config, placar zerado |
| `lobby` | líder, telão mestre | nada | Volta todos ao lobby |
| `pausa` | líder, telão mestre | `valor: boolean` (H7.3) | Pausa (`true`) ou retoma (`false`) a partida. Repetir o mesmo valor não faz nada. Sem partida rolando, ou com a partida acabada, é ignorado. A pausa do telão mestre só o telão mestre retoma: o líder recebe `erro` `PAUSA_DO_TELAO`, a não ser que o PC esteja 30 s sem sinal (H7.4a, `lobby.pausaSemPc`) |
| `expulsar` | líder, telão mestre | `id` (H7.2) | Tira o controle `id` da sala (no lobby ou na partida, conectado ou sem sinal) e bloqueia o aparelho dele até a sala fechar. O líder não se expulsa. Alvo que não existe: `erro` `ALVO_INVALIDO` |
| `perdoar` | líder, telão mestre | `id` (H7.4b) | Tira da lista de bloqueados o aparelho do removido `id` (um dos `lobby.expulsos`). Ele só volta a poder entrar. `id` que não está na lista: `erro` `ALVO_INVALIDO` |
| `trancar` | líder, telão mestre | `valor: boolean` (H7.4b) | Tranca (`true`) ou destranca (`false`) a sala. Trancada, o `ola` de controle sem token recebe `SALA_FECHADA`; quem já é da sala volta com o token. Repetir o mesmo valor não faz nada |
| `lider` | líder, telão mestre | `id` (H7) | Passa a liderança da sala ao jogador `id` (conectado). Passar a quem já é o líder não faz nada. Alvo que não existe ou está sem sinal: `erro` `ALVO_INVALIDO` |
| `camera` | telão | `modo: "tv" \| "aerea"` | Só informa (o telão troca sozinho; serve para estatística/futuro) |
| `ping` | qualquer | `c` (hora do aparelho em ms) | Medir ping e relógio |

**Entrada e reconexão (F1):**
- Telão `criar` abre sala nova; `assistir` entra numa sala pelo código. O telão principal é sempre o mais antigo ainda conectado.
- Controle sem `token` vira jogador novo. Com `token` válido volta para o mesmo jogador, mesmo se a conexão antiga ainda parecer aberta (a antiga é fechada com código 4002). Token que não existe mais responde `TOKEN_EXPIRADO` **sem fechar a conexão**: o aparelho manda um `ola` novo sem token.
- A vaga de quem cai fica guardada por 30 s (`lobby.jogadores[].conectado = false`). O líder só deixa de ser líder quando a vaga dele vence, não quando ele cai (ver a seção 14: o PC escolhe o novo, ou o celular conectado mais antigo assume em 15 s).
- Códigos de fechamento do WebSocket: 4000 sem `ola` em 5 s, 4001 versão errada, 4002 o mesmo jogador entrou em outro aparelho, 4003 `ola` recusado (o motivo vem antes, em `erro`), 4004 sala encerrada, 4005 expulso da sala (H7.2). Com 4002, 4004 e 4005 o site não tenta reconectar.
- HTTP extra: `GET /saude` (salas, conexões, pior passo) e `GET /rede` (`{ ips: [...] }`, os IPv4 do PC na rede local, para o telão montar o QR quando está aberto em `localhost`).

Mensagem de quem não tem permissão (por exemplo `config` de quem não é o líder, ou qualquer ação de um telão que não é mestre) é ignorada e responde `erro` `SEM_PERMISSAO`.

---

## 3. JSON: servidor → aparelho

| `t` | Para quem | Campos |
|---|---|---|
| `bemvindo` | quem mandou `ola` | `papel`, `sala`, `principal?` (telão), `mestre?` (telão, H7: é o PC e pode agir), `chave?` (só para o telão que criou a sala, H7), `id?`, `token?`, `dono?` (controle: é o líder; o nome vem de quando se chamava Dono) |
| `aviso` | todos (H7) | `texto`: um aviso curto para mostrar na tela uns segundos (hoje: quem virou líder e por quê). Telão: faixa embaixo; celular: toast |
| `mira` | todos, quando a lista muda (H1) | `miras: [{ de, para, numero, alto }]`: quem está mirando um passe agora (PASSE apertado com a bola), quem receberia a bola, o número da camisa dele e se é lançamento. Lista vazia = ninguém mirando |
| `donos` | todos, sempre que o controle muda de mãos (G1) | `donos: [{ slot, id, nome }]`: a lista completa de jogadores que têm um humano no controle agora; o que não está nela é bot |
| `lobby` | todos da sala, a cada mudança | `sala`, `config`, `jogadores: [{ id, apelido, lado, pronto, dono, conectado }]` (`dono` = é o líder; nenhum é `true` enquanto a sala está sem líder), `telas` (quantidade), `emPartida`, `pausada` (H7.3), `pausadaPor?` (`"lider"` ou `"tela"`, só com `pausada: true`), `pausaSemPc?` (H7.4a, `true` só quando o PC pausou e está 30 s sem sinal), `trancada` (H7.4b), `expulsos: [{ id, apelido }]` (H7.4b: os removidos com o aparelho bloqueado; o `id` é o de `perdoar`; o identificador do aparelho nunca vai) |
| `partida` | todos, no começo; **reenviada** a quem entra ou reconecta com a partida rolando e a todos sempre que o elenco muda (humano assume vaga de bot, sai ou volta) | `config`, `campo: { comp, larg, golLarg, golAlt, areaComp, areaLarg, paredes }`, `elenco: [{ slot, time: 0 \| 1, numero, nome, humano, idControle?, goleiro }]`, `tickHz: 60`, `snapHz: 30`, `tick0` |
| `voce` | só aquele controle; ao mudar e a cada 1 s, no máximo 10/s | `slot`, `time`, `numero`, `cor`, `comBola`, `situacao: "normal" \| "lateral" \| "escanteio" \| "falta" \| "caido" \| "espera"` |
| `evento` | todos | `tick`, `tipo`, `dados` (tabela abaixo) |
| `fim` | todos | `placar: [casa, visitante]`, `gols: [{ slot, tick, contra }]`, `destaques: { artilheiro, assistencias, desarmes }` |
| `pong` | quem mandou `ping` | `c` (o que veio), `s` (hora do servidor em ms) |
| `principal` | telão | `valor: boolean`. Avisa que este telão passou a ser (ou deixou de ser) o telão principal, porque o principal anterior saiu |
| `erro` | quem causou | `codigo`, `msg` (em português, para mostrar na tela) |

### 3.1 Tipos de `evento`
| `tipo` | `dados` |
|---|---|
| `apito` | `motivo: "inicio" \| "fim" \| "falta" \| "reinicio"` |
| `saida` | `time` |
| `chute` | `slot`, `forca`, `tipoDeChute?` (`"canudo" \| "chapada" \| "trivela" \| "cavadinha"`, H2: só nos chutes do humano com tipo; o chute reto de sempre não traz) |
| `passe` | `de`, `para?`, `alto: boolean` |
| `roubo` | `slot`, `de`, `jeito: "bote" \| "carrinho"` |
| `falta` | `de`, `em`, `x`, `z` |
| `lateral`, `escanteio`, `tiroDeMeta` | `time`, `x`, `z` |
| `trave` | `x`, `y`, `z` |
| `defesa` | `slot`, `encaixou: boolean` |
| `gol` | `time`, `slot`, `assistencia?`, `contra: boolean`, `placar: [a, b]`, `nome?`, `nomeAssistencia?` (quem fez e quem deu a assistência, pelo nome na hora do gol: o humano já pode ter trocado de jogador, G1) |
| `fim` | `placar` |

### 3.2 Códigos de `erro`
`VERSAO`, `SALA_NAO_EXISTE`, `SALA_CHEIA` (6 controles), `LADO_CHEIO` (3 por time), `TELAS_CHEIAS`, `SERVIDOR_CHEIO`, `APELIDO_INVALIDO`, `SEM_PERMISSAO`, `MENSAGEM_INVALIDA`, `TOKEN_EXPIRADO`, `ALVO_INVALIDO` (H7: o jogador pedido não existe ou, em `lider`, está sem sinal; não é fatal), `EXPULSO` (H7.2: o aparelho foi expulso; fatal, vem com o fechamento 4005), `PAUSA_DO_TELAO` (H7.3: o líder tentou retomar uma pausa do PC que ainda está por perto; não é fatal), `SALA_FECHADA` (H7.4b: a sala está trancada e o `ola` não é de quem já é da sala; fatal para esse `ola`, a conexão fecha com 4003 como as outras recusas).

---

## 4. Binário: comando do controle (7 bytes)

| Byte | Campo | Tipo | Significado |
|---|---|---|---|
| 0 | tipo | u8 | sempre `1` |
| 1 | ang | u8 | direção do joystick, 0 a 255 = 0 a 360°; 0 = direita da tela do celular, sentido anti-horário |
| 2 | mag | u8 | força do joystick, 0 a 255, quantizada em 16 níveis (múltiplos de 17) |
| 3 | seguros | u8 | botões apertados agora: bit0 CHUTE, bit1 PASSE (H3: o bit2, que era CORRER, ficou livre e o servidor ignora) |
| 4 | acao | u8 | última ação concluída: 0 nenhuma, 1 CHUTE solto, 2 PASSE tocado, 3 PASSE segurado |
| 5 | forca | u8 | da ação: 1 = carga do chute (0 a 255); 3 = tempo segurado até 1 s (0 a 255) |
| 6 | acaoSeq | u8 | soma 1 a cada ação nova (volta a 0 depois de 255) |

Regras de envio no controle:
- **Mudança de botão (apertou ou soltou) sai na hora**, sem esperar o limite de taxa. Nunca perder borda.
- Mudança só do joystick respeita o limite de 30 por segundo e só sai se `ang` ou `mag` mudou de verdade.
- Sem mudança: reenvia o último pacote a cada 1 s (serve de "estou aqui"). Como `acaoSeq` não mudou, o servidor não repete a ação.
- A carga do chute e o tempo do PASSE são medidos **no celular** (entre apertar e soltar), para o atraso de rede não mudar a força.

Como o servidor interpreta (com o estado atual do jogador):
- CHUTE **apertou** (bit0 subiu), nesta ordem de prioridade: bola em altura de voleio → chuta na hora com força 0,7; sem a bola → **troca de jogador** (G1; era o carrinho); com a bola → começa a "carregar" (só visual).
- `acao = 1` com a bola → chute com `forca / 255`. Sem a bola → ignora.
- PASSE **apertou** sem a bola → bote. Se continuar **segurado** por 0,3 s sem a bola (bit1 ainda ligado) → carrinho (G1, provisório). Não há campo novo no pacote: o servidor mede o tempo desde o aperto.
- `acao = 2` → passe rasteiro. `acao = 3` → lançamento.
- **A ação só vale se o jogador já tinha a bola quando apertou o botão** (o servidor guarda isso no momento do aperto). Sem isso, quem rouba a bola num bote ou carrinho e solta o botão logo depois dispararia um passe ou chute sem querer.
- `acaoSeq` igual ao último processado → ignora a ação (o resto do pacote vale).

Direção: o ângulo do joystick é relativo à **tela do telão** (cima no celular = para longe da câmera de TV). A câmera de TV é fixa no lado +Z olhando para -Z, então: direita do celular = +X, cima do celular = -Z. O servidor converte assim: `dirX = cos(ang)`, `dirZ = -sin(ang)`. A câmera Aérea usa a mesma orientação.

---

## 5. Binário: snapshot (servidor → telão)

Cabeçalho, 12 bytes:

| Byte | Campo | Tipo |
|---|---|---|
| 0 | tipo (`2`) | u8 |
| 1 | quantidade de jogadores | u8 |
| 2 a 5 | tick | u32 |
| 6 a 7 | relógio restante em décimos de segundo | u16 |
| 8 | gols da Casa | u8 |
| 9 | gols do Visitante | u8 |
| 10 | fase: 0 lobby, 1 pré-jogo, 2 jogo, 3 gol, 4 reinício, 5 fim | u8 |
| 11 | slot de quem domina a bola (255 = ninguém) | u8 |

Bola, 12 bytes: `x, y, z` em centímetros (i16 cada) e `vx, vy, vz` em cm/s (i16 cada).

Cada jogador, 10 bytes:

| Offset | Campo | Tipo |
|---|---|---|
| 0 | slot | u8 |
| 1 a 2 | x em cm | i16 |
| 3 a 4 | z em cm | i16 |
| 5 | direção do corpo (0 a 255 = 0 a 360°) | u8 |
| 6 | velocidade em passos de 0,05 m/s | u8 |
| 7 | animação (tabela abaixo) | u8 |
| 8 | flags: bit0 caído, bit1 (livre desde a H3; era "arrancando"), bit2 com bola, bit3 carregando chute, bit4 humano | u8 |
| 9 | carga do chute (0 a 255) | u8 |

Tamanho com 12 jogadores: 12 + 12 + 120 = **144 bytes**.

Animações: 0 Parado, 1 Corrida, 2 (reservada, era Arrancada; removida na H3), 3 Chute, 4 Passe, 5 Carrinho, 6 Queda, 7 Comemoracao, 8 GoleiroParado, 9 GoleiroMergulhoEsq, 10 GoleiroMergulhoDir, 11 Cabeceio, 12 GoleiroComBola, 13 Cobranca, 14 Recepcao (H1: amortece a bola que chega).

Slots: Casa usa 0 a 5 (0 é o goleiro), Visitante usa 6 a 11 (6 é o goleiro).

---

## 6. Tempo
- O servidor manda `tick` em todo snapshot; `tick / 60` é o tempo do jogo em segundos.
- O telão estima o relógio do servidor com `ping`/`pong` a cada 2 s (média dos 5 últimos, descartando o maior).
- O telão desenha o instante `tempoServidorEstimado - atrasoInterpolacao` e interpola entre os dois snapshots em volta. Se faltar snapshot (atraso de rede), extrapola até 100 ms com a velocidade e depois congela.

---

## 7. Como a F2 implementou (acréscimos ao que está acima)

- `lobby` ganhou `emPartida: boolean`: telão e controle trocam entre lobby e jogo por ele (quando o líder manda `lobby`, o servidor apaga a partida e manda `emPartida: false`).
- `partida` ganhou `cores: [casa, visitante]` (hexadecimal da camisa de cada time; se as duas forem iguais o Visitante usa a reserva). `config.modo` vem sempre `"arena"` na F2 e `config.n` já é o efetivo (sobe até 5 se um time tem mais humanos).
- Quem entra com a partida rolando (sem vaga) recebe `partida` e um `voce` com `slot: -1` e `situacao: "espera"`; entra de verdade na próxima partida (Revanche refaz o elenco com todos que estão na sala).
- `fim.destaques.artilheiro`, `assistencias` e `desarmes` são `{ slot, quantidade }` ou `null` (os desarmes entram na F3).
- Depois do `fim` o servidor para de rodar a partida e manda um último snapshot (fase 5). `revanche` (só o líder ou o telão mestre, só depois do fim) começa outra partida com placar zerado; `lobby` (só o líder ou o telão mestre) volta todos ao lobby.
- Na F2 a ação `acao = 3` (PASSE segurado) sai como passe rasteiro; o lançamento por cima entra na F3. CHUTE e PASSE sem a bola ainda não fazem nada (carrinho e bote na F3).
- O telão estima o relógio do servidor pelo menor valor de (hora que o snapshot chegou menos hora do tick dele) nos últimos ~3 s, em vez de ping/pong. Só as diferenças importam para interpolar; o ping continua aparecendo na tela.
- Rotas de teste (só com `NODE_ENV=test`): `POST /teste/posicionar` (`{ sala, id, x, z, bolaX, bolaZ, dir? }` põe o jogador do controle `id` e a bola, e solta o jogo) e `GET /teste/estado?sala=ABCD` (o snapshot atual em JSON).

## 8. Como a F3 implementou (acréscimos)

- `partida.id`: número da partida na sala. Reenvio com o **mesmo** `id` é só mudança de elenco (humano entrou, saiu ou assumiu vaga de bot); o telão não reinicia a cena e o celular não solta o dedo. `id` novo = partida nova (Revanche).
- O `elenco` agora traz os **12 jogadores** (humanos, bots e os dois goleiros, slots 0 e 6). Bot tem `humano: false`; goleiro tem `goleiro: true`.
- `voce.situacao`: `lateral` (também no tiro de meta, em que só o PASSE vale), `escanteio` e `falta` (CHUTE vira cruzamento) para quem está cobrando; `caido` para quem levou falta ou está no chão depois do carrinho. O celular apaga os botões que não valem.
- Eventos novos usados: `roubo` (`slot`, `de`, `jeito: "bote" | "carrinho"`), `falta` (`de`, `em`, `x`, `z`; o time que cobra é o de quem caiu), `lateral`, `escanteio`, `tiroDeMeta` (`time`, `x`, `z`) e `defesa` (`slot`, `encaixou`).
- Quem entra com a partida rolando assume o lugar de um bot do time com **menos humanos** (empate: Casa). Não dá para escolher o lado nesse caso. Só com humanos nos dois times completos fica em espera.
- Humano que cai: um bot joga por ele até ele voltar (o `token` devolve o controle). Vaga que vence (30 s) vira bot de vez e o `partida` é reenviado.
- `fim.destaques.desarmes` passa a vir preenchido (bote e carrinho que tiram a bola do dono).
- Servidor: variável `SEM_BOTS=1` (só testes) joga 1 contra 1 sem bots nem goleiros.

## 9. Como a G1 implementou (controle estilo FIFA: acréscimos)

- **O jogador de cada controle muda durante a partida.** O comando binário (7 bytes) não mudou: o servidor entrega cada pacote ao jogador que aquele controle controla *agora*. O pacote carrega o estado dos botões, então um botão segurado na hora da troca não vira aperto novo.
- `partida.elenco` descreve o estado de **quando a mensagem saiu**: `humano`, `idControle` e `nome` (apelido do humano, ou nome do bot). Ganhou `nomeBot?`: o nome do jogador quando é o bot que joga. Toda vaga de linha tem `nomeBot`, também as em que o humano começou.
- `donos` (servidor para todos): `{ t: "donos", donos: [{ slot, id, nome }] }`. Lista completa; o telão e o controle aplicam por cima do elenco (`aplicarDonos` no núcleo): quem está na lista vira humano com aquele apelido, os outros voltam a bot com o `nomeBot`. Sai antes dos eventos do mesmo passo. Quem entra ou volta recebe o `partida` já com o elenco de agora.
- `voce` continua só para o celular dele e é reenviado na hora da troca (`slot` e `numero` novos). O celular pisca a faixa quando o `slot` muda.
- O snapshot não mudou: o bit `humano` de cada jogador já era o do momento.
- `fim.gols[].nome` e `fim.destaques.*.nome` trazem o nome de quem fez (o campeonato soma pelo apelido, pela mesma conta).
- Limites: 3 humanos por time, 6 controles por sala. Quem tenta o 4º do lado recebe `LADO_CHEIO`; o 7º controle, `SALA_CHEIA`.

## 10. Como a H1 implementou (recepção e mira do passe: acréscimos)

- **`mira`** (servidor para todos): `{ t: "mira", miras: [{ de, para, numero, alto }] }`. Lista COMPLETA, só sai quando muda. O servidor confere a cada snapshot (30 Hz): um humano entra na lista enquanto PASSE está apertado com a bola e há um companheiro que receberia o passe; `alto` vira verdadeiro depois de 0,25 s segurando (lançamento). Sai da lista ao soltar, ao perder a bola e no fim da partida. O telão desenha o anel e a linha; o celular só mostra o aviso se o `de` for o jogador dele (`voce.slot`).
- **Animação 14 `Recepcao`** no snapshot, por 0,2 s, quando o jogador controlado por humano amortece uma bola que chega.
- O pacote binário do controle **não mudou**: a ajuda do passe usa o joystick e os botões de sempre (joystick solto = escolhe o companheiro mais à frente e livre).

## 11. Como a H2 implementou (chute com tipo e chão menos escorregadio: acréscimos)

- O evento `chute` ganhou `tipoDeChute?` (`canudo`, `chapada`, `trivela` ou `cavadinha`). (H4: o telão não mostra mais o nome.) O pacote do controle e o snapshot **não mudaram**: o efeito da bola só aparece na posição interpolada (a bola curva sozinha).
- Nada novo para o celular: o jogador continua com um botão só.

## 12. Como a H3 implementou (sem stamina e passe refeito: acréscimos)

- **Sem stamina e sem botão CORRER.** O pacote do controle continua com 7 bytes, mas o byte 3 (`seguros`) só usa os bits 0 (CHUTE) e 1 (PASSE); o bit 2 ficou livre e o servidor o ignora (um celular antigo que ainda mandasse CORRER não quebra nada). A mensagem `voce` **perdeu o campo `energia`**. No snapshot, a flag bit1 (era "arrancando") ficou livre, e a animação 2 (Arrancada) está reservada: não é mais enviada. A velocidade do jogador vem da inclinação do joystick (`mag`): 0,10 ou menos = parado, 0,95 ou mais = velocidade máxima, entre os dois uma curva suave.
- **Passe:** nenhuma mensagem nova. `mira`, o anel e o texto "Passe para #N" são os da H1; a diferença é que agora a mira aparece sempre que há um companheiro (sem ninguém no cone, mostra o mais perto da direção do joystick).

## 13. Como a H4 implementou (goleiro, chute de longe, mira: acréscimos)

- **Nada mudou no protocolo.** O evento `chute` ainda leva `tipoDeChute?`, mas o telão deixou de desenhar o nome. O goleiro lançando de mão usa o evento `passe` de sempre, com `alto: true` e, quando há receptor, `para`; o controle passa ao receptor humano como em qualquer passe (mensagem `donos`). O evento `defesa` com `encaixou: true` também sai quando o goleiro segura a bola no mergulho.

## 14. Como a H7.1 implementou (líder da sala e PC mestre: acréscimos)

Decisões do Samuel em `PLANO-MENU.md` (seção 2.5). Esta fase só mexe em quem manda; pausa, expulsar, trocar de time e o menu vêm nas fases seguintes e entram aqui.

- **Líder.** O "Dono" virou **líder**. O campo de `bemvindo` e de `lobby.jogadores[]` continua se chamando `dono`. Deixou de ser "o primeiro da lista": a sala guarda o `liderId`. O primeiro controle a entrar é o líder provisório (sem aviso). O líder passa a liderança com `lider` (`id` de um celular conectado); o PC também.
- **Telão mestre (o PC).** O telão que cria a sala (`ola` com `acao: "criar"`) é o **mestre** e recebe, só nele, `bemvindo.chave` (32 caracteres hexadecimais). O navegador do PC guarda a chave por código de sala (`localStorage`, com `sessionStorage` de reserva) e a manda em todo `ola` de `assistir` (`chave`), inclusive ao recarregar a página e ao reconectar depois de uma queda de rede: o servidor responde `bemvindo.mestre: true`. Dois telões com a chave são mestres ao mesmo tempo (o novo pode chegar antes de o antigo ser notado como caído). Telão sem chave, com chave errada ou de uma sala em que ninguém criou nada só assiste (`mestre: false`) e não fica sabendo se a chave existe. A chave nunca vai em `lobby` nem para controle.
- **O que o mestre pode:** `lider`, `config`, `comecar`, `revanche`, `lobby`, `zerar` (o que o líder pode na gestão da sala). `lado` e `pronto` continuam sendo de quem joga. O telão que só assiste manda `camera` e mais nada. Qualquer recusa vira `erro` **que não é fatal** e **não fecha** a conexão do telão (o telão mostra o texto embaixo, uns segundos, em vez de voltar à tela inicial).
- **Sem líder.** Quando a vaga do líder vence (30 s sem conexão), com um celular conectado e o PC mestre conectado, a sala fica **sem líder**: nenhum `jogadores[].dono` é `true`, todo mundo recebe `aviso` ("O líder saiu da sala. O PC escolhe o novo líder; em 15 s o mais antigo assume.") e só o PC pode agir. O PC tem `MENU.liderAutoEscolheAposS` (15 s) para mandar `lider`; passado o prazo o celular **conectado** mais antigo assume. Sem PC mestre conectado (ou se ele cai durante a espera) o mais antigo assume na hora. Sem nenhum celular conectado, a sala espera e o próximo que entrar vira o líder provisório. Quem entra durante a espera não vira líder.
- **`aviso`** (servidor para todos): `{ t: "aviso", texto }`. A cada mudança de líder, todos leem "Fulano agora é o líder (motivo)." e o novo líder lê "Você é o líder agora (motivo).". Motivos: escolhido pelo PC; Fulano passou a liderança; o líder anterior saiu da sala.
- **Versão 2.** `VERSAO_PROTOCOLO` subiu de 1 para 2: um aparelho com a página velha em cache recebe `VERSAO` ("Atualize a página") em vez de ficar sem entender os avisos.

## 15. Como a H7.2 implementou (expulsar e bloqueio do aparelho: acréscimos)

- **`expulsar`** (`{ t: "expulsar", id }`): o líder (celular) e o telão mestre (o PC, pelo lobby) tiram um controle da sala, no lobby ou na partida, conectado ou sem sinal (expulsar quem está sem sinal libera a vaga sem esperar os 30 s). O líder não se expulsa (`SEM_PERMISSAO`); o PC expulsa qualquer um, inclusive o líder. Outro controle, ou telão que só assiste, recebe `SEM_PERMISSAO`. `id` que não existe mais: `ALVO_INVALIDO`, que não é fatal.
- **O que acontece com quem é expulso.** Sai da lista; o `token` dele deixa de valer. Na partida, o jogador que ele controlava vira bot na hora, no lugar onde está (a mesma saída de quando a vaga vence), e `donos`, `partida` (elenco) e `lobby` são reenviados. Ele recebe `erro` `EXPULSO` e a conexão é fechada com **4005**. Todos os outros recebem `aviso` ("Removido da sala: Fulano."). Se era o líder, vale a regra da seção 14: a sala fica sem líder e o PC tem 15 s para escolher o novo.
- **Bloqueio do aparelho.** O `ola` do controle leva `aparelho`, um identificador que o celular sorteia na primeira vez e guarda no `localStorage` (`b3d.aparelho`). Ao expulsar, a sala guarda esse identificador numa lista de bloqueados que vale **até a sala fechar** (nem o tempo nem a limpeza do servidor a esvaziam). Um `ola` de controle com um `aparelho` bloqueado recebe `erro` `EXPULSO` e o fechamento **4005**, com ou sem `token` (essa checagem vem antes de tudo). Se o jogador voltou com outro aparelho pelo `token`, o bloqueio vale para o de agora. O identificador **nunca** sai em mensagem nenhuma (nem em `lobby`). Quem limpa os dados do navegador, usa aba anônima ou vem de uma página velha (sem `aparelho`) não fica bloqueado: é o combinado para um grupo de amigos, o PC vê quem entra.
- **4005 no site.** `FECHAMENTOS_SEM_RECONEXAO` (`comum/cliente.ts`) = 4002, 4004 e 4005: o cliente não reconecta sozinho. O celular volta à tela de entrada com "Você foi removido da sala." e esquece o `token`; o erro `EXPULSO` é fatal (`ERROS_FATAIS`).
- **PC.** Na linha de cada jogador do lobby do telão mestre há o botão "Expulsar" (e o "Tornar líder" da H7.1). Expulsar pede um segundo clique em até 3 s ("Confirmar?"). O celular do líder ainda não tem tela para expulsar; vem com o menu (H7.4).

## 16. Como a H7.3 implementou (pausa: acréscimos)

- **`pausa`** (`{ t: "pausa", valor }`): o líder (celular) e o telão mestre (o PC) pausam e retomam. Só vale com a partida rolando (no lobby ou na tela de fim, é ignorado, sem erro); repetir o mesmo valor não faz nada, nem manda outro `lobby`.
- **Quem retoma.** A pausa do líder, o líder e o PC retomam. **A pausa do PC só o PC retoma:** o líder que tentar recebe `erro` `PAUSA_DO_TELAO` ("O PC pausou o jogo; só ele retoma."), que não é fatal. Pausar o que já está pausado não troca quem pausou.
- **`lobby.pausada` e `lobby.pausadaPor`.** A pausa vai no `lobby` (que sai a cada mudança e a quem entra), não numa mensagem própria: quem entra ou recarrega com a sala pausada já fica sabendo. `pausadaPor` (`"lider"` ou `"tela"`) só vem com `pausada: true`.
- **O que para.** O laço da sala não roda passo nenhum: nada se mexe, o relógio da partida não anda (nem a cobrança automática de 5 s, que conta em ticks) e **não sai snapshot**. Ao pausar sai **um último snapshot**, do tick em que parou, para os telões. ~~A vaga guardada de quem cai (30 s) segue em hora real~~ (**mudou na H7.4a: os prazos da sala ficam parados na pausa, ver seção 17**). Expulsar e passar a liderança funcionam com o jogo pausado.
- **Quem entra com a sala pausada.** Recebe `partida`, `voce` e o `lobby` com a pausa; o **telão** recebe também **um snapshot** (parado ninguém manda snapshot, e sem ele o campo ficaria vazio). Parado, continua sem snapshot.
- **Ao retomar.** O laço recomeça do zero (sem "recuperar" o tempo parado numa rajada de passos) e a partida descarta o que foi apertado com o jogo parado (`Partida.aoRetomar`, da H7.0): um chute soltado na pausa não sai e o CHUTE sem a bola apertado na pausa não vira troca de jogador. Os comandos continuam sendo recebidos e guardados durante a pausa; o joystick vale o do momento da retomada.
- **Voltar ao lobby** (`lobby`) limpa a pausa: a próxima partida começa rodando.
- **No site.** O telão congela o que se mexe sozinho (o interpolador mostra o último snapshot parado, sem seguir a bola; animações dos jogadores, rede do gol e torcida andam com `dt` zero; o replay do gol e a espera de 1,4 s antes dele contam em "hora de jogo", que não anda pausada), para o som e mostra "JOGO PAUSADO". Ao retomar o interpolador reancora o relógio (sem o jogo aos soquinhos nem voltar no tempo). A câmera do telão pode levar alguns segundos para assentar depois de pausar, porque suaviza o movimento. O PC pausa e retoma com a tecla **P**; a tela de pausa tem "Retomar" para quem pode retomar; os outros só veem "Jogo pausado". (Os botões provisórios "Pausar (P)" do PC e ⏸ do celular da H7.3 foram trocados pelo menu na H7.4a, seção 17.)

## 17. Como a H7.4a implementou (menu: pausa, acabar a partida e os prazos da sala)

Nenhuma mensagem nova. Muda o que o servidor faz com o tempo durante a pausa, e um campo novo no `lobby`.

- **Os prazos da sala param na pausa.** A sala passa a ter um "relógio da sala" que anda como a hora real, **menos o tempo em que a partida ficou pausada**. Com ele correm os dois prazos de jogo: a **vaga guardada de quem caiu (30 s)** e a **janela de 15 s do PC para escolher o líder** (`MENU.liderAutoEscolheAposS`). Motivo: numa pausa longa os celulares dormem e caem; sem isto cada um perderia a vaga (virando bot) e a liderança só por causa da pausa. Quem cai antes da pausa continua com o que faltava; quem cai durante a pausa começa os 30 s ao retomar. O que é da conexão, e não do jogo, segue em hora real: a sala vazia apagada (`salaVaziaApagaAposS`) e os dois prazos abaixo. **Sem pausa nada mudou.** O `Jogador.venceEm` está agora na hora do relógio da sala, não na hora real.
- **Passar a liderança na hora não é prazo.** Sem PC mestre conectado, o celular conectado mais antigo continua assumindo na hora, pausado ou não (o que parou foi só a espera dos 15 s).
- **`lobby.pausaSemPc`.** Se o PC pausou (`pausadaPor: "tela"`) e ficou sem nenhum telão mestre conectado por `MENU.pausaSemPcLiberaLiderS` (30 s, em hora real), o servidor manda um `lobby` com `pausaSemPc: true` e **o líder passa a poder retomar** a pausa do PC (sem `PAUSA_DO_TELAO`). Jogador comum e telão que só assiste continuam sem poder. Se o PC volta (qualquer telão mestre entra, inclusive outra aba com a chave), o campo some e o líder volta a receber `PAUSA_DO_TELAO`; se ele cair de novo, a contagem recomeça do zero. Pausa do líder: o PC fora não muda nada. O campo só vem nessa situação.
- **Pausa órfã.** Como os prazos acima ficam parados, uma pausa sem ninguém que possa retomá-la (nenhum telão mestre conectado e o líder também fora, ou sem líder) ficaria parada para sempre. Se isso durar `MENU.pausaOrfaRetomaAposS` (30 s em hora real, contados pelo `varrer`, então 30 a 31 s), **a partida retoma sozinha** e a sala manda o `aviso` "Ninguém estava com o jogo pausado: a partida continuou.". Com o PC conectado, ou o líder conectado, isso nunca dispara, por mais longa que seja a pausa. Depois de retomar, os prazos (parados) voltam a andar e a liderança passa pelo caminho de sempre.
- **Acabar a partida** é a mensagem `lobby` que já existia (líder ou PC mestre), agora também chamada no meio do jogo, pausado ou não. O resultado parcial **não** entra no campeonato; ninguém perde o lado nem o apelido; a pausa é desfeita (e o tempo parado entra na conta do relógio da sala); o `pronto` volta a falso ao começar a próxima. Dois pedidos ao mesmo tempo: o segundo só repete o `lobby`, sem erro.
- **O menu no site.** O celular do **líder** tem o botão **☰** no canto de cima da tela de jogo; o **PC** tem o botão "☰ Menu" (embaixo, à direita) e a tecla **Esc** (se a tabela estiver aberta, o Esc fecha a tabela primeiro). Os dois são clicáveis também por cima da tela de pausa. Itens: "Pausar o jogo" / "Retomar o jogo" (só aparece Retomar para quem o servidor deixa retomar; quando não, o menu diz por quê), "Acabar a partida" (**dois toques**: o primeiro vira "Confirmar: acabar a partida" por 3 s) e "Fechar". No PC, na tela de fim, o menu só tem "Voltar ao lobby" (sem confirmação). ~~Jogador comum e telão que só assiste não têm menu.~~ (**mudou na H7.4b: o jogador comum tem o menu, só para convidar; ver seção 18.** O telão que só assiste continua sem.) O menu se redesenha a cada `lobby` e fecha sozinho se a pessoa deixou de poder (o líder foi trocado, a partida acabou). Abrir o menu no celular larga o joystick e os botões; abrir no PC desliga as teclas C, N, L e T (a tabela) enquanto estiver aberto. **O menu aberto não pausa o jogo** ("Pausar" é um item). A tecla **P** do PC continua. Convidar, a lista com Expulsar e Perdoar e "Trancar sala" vieram na H7.4b (seção 18).

## 18. Como a H7.4b implementou (Trancar sala, Perdoar, Convidar e a lista de jogadores)

Duas mensagens novas (`trancar`, `perdoar`), dois campos novos no `lobby` (`trancada`, `expulsos`) e um código de erro novo (`SALA_FECHADA`). A permissão é sempre conferida no servidor: o líder pelo celular, o telão mestre (o PC) pelo telão.

- **Trancar sala.** `trancar { valor }` guarda `Lobby.trancada` (para todos verem o mesmo) e **não** tira ninguém, não pausa nada e não manda `aviso`. A ordem em que `entrarControle` decide, sempre nesta ordem: **(1)** aparelho bloqueado: `EXPULSO` + fechamento 4005, trancada ou não; **(2)** `ola` com token válido: entra normal (também com a partida rolando ou pausada, e a vaga que ficou parada na pausa); token que não existe mais: `TOKEN_EXPIRADO` (o aparelho tenta de novo sem token); **(3)** `ola` sem token com a sala trancada: `SALA_FECHADA`; **(4)** o resto (apelido, sala cheia). Quem perdeu a vaga (passaram os 30 s) deixou de ser da sala: `TOKEN_EXPIRADO` e depois `SALA_FECHADA` até o líder destrancar. **Telão que só assiste continua entrando** (e o PC com a chave também): a sala trancada é sobre quem joga; ele só vê `trancada: true` no `lobby`. Repetir o mesmo valor não faz nada (nem `lobby` repetido). O estado é da sala, não da partida: sobrevive a Revanche e Lobby.
- **`SALA_FECHADA`** está em `ERROS_FATAIS`: o celular volta à entrada com "A sala está trancada. Peça ao líder para destrancar." e não tenta sozinho.
- **Perdoar.** `Lobby.expulsos` lista, na ordem em que saíram, os removidos que mandaram o identificador do aparelho no `ola` (quem não mandou saiu mas não há o que bloquear, então não aparece). O `id` é o do jogador que foi removido (nunca reaproveitado). Expulsar duas vezes o mesmo aparelho (duas abas) deixa uma linha só. `perdoar { id }` tira esse aparelho dos bloqueados: ele **só volta a poder entrar**, digitando o código de novo (nada o traz sozinho), e com a sala trancada ainda recebe `SALA_FECHADA`. `id` fora da lista (já perdoado, ou de quem nunca foi removido): `ALVO_INVALIDO`, não fatal. **O perdão é por pessoa**, não "limpar a lista inteira" como o plano dizia, para não soltar quem se queria barrar junto. O identificador do aparelho nunca sai do servidor (nem no `lobby`).
- **Quem tem o menu (muda em relação à H7.4a).** Agora vale **no lobby e no jogo**: o **PC** (lobby e tela do jogo inteira, inclusive a tela de fim), o **líder** (lobby e jogo rolando; na tela de fim o celular já tem Revanche e Lobby) e o **jogador comum**, só para convidar. O telão que só assiste não tem. Itens do PC e do líder: Pausar/Retomar e Acabar a partida (só no jogo), **Trancar a sala / Destrancar a sala** (sem confirmação: dá para desfazer na hora), o bloco **Convidar** e a lista. O menu fica aberto depois de trancar, expulsar e perdoar (dá para ver o resultado) e fecha ao pausar, retomar e acabar.
- **Convidar.** Mostra o código da sala. No **PC**: o QR e o endereço (o mesmo do lobby; a biblioteca do QR só existe no telão). No **celular**: o link desta mesma página (a mesma origem e página, só com `?sala=` e o `?srv=` se houver; **nada mais da URL vai junto**, nem o token), o botão "Compartilhar" (a folha de compartilhar do celular, onde existir) e "Copiar link". **Trancada**: o QR, o endereço e o link somem de todos os lugares, no menu e no lobby do telão (que ganha "Sala trancada: só entra quem já estava na sala."); o código continua visível.
- **Lista de jogadores.** Só para o PC e o líder: cada jogador com as etiquetas "Líder", "você" e "sem sinal" e o botão **Expulsar com dois toques** (o primeiro vira "Confirmar?" por 3 s). O líder não tem o botão contra si mesmo (o servidor recusaria); o PC pode expulsar qualquer um. Abaixo, **Removidos**, cada um com **Perdoar** (um toque). A lista é recalculada a cada `lobby`, então some quem saiu e todos os menus convergem. O "Tornar líder" **não** entrou nesta lista: continua só no lobby do PC (H7.1).
- **Layout.** O painel do PC tem duas colunas (ações e lista à esquerda, convite à direita). O do celular usa duas colunas só em paisagem; o botão "Fechar" fica fixo no pé do painel, que rola quando a lista cresce.
