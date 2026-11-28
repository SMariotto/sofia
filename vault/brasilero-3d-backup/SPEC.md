# SPEC: Brasilero 3D

Versão 1.0, 04/11/2026. Fonte da verdade do jogo. Se o código e esta SPEC discordarem, vale a SPEC até o Samuel decidir o contrário. Se algo aqui for impossível ou ruim na prática, **não invente**: registre em `projeto/PROGRESSO.md` (seção "Dúvidas para o Samuel") e siga com a alternativa mais simples.

Todos os números de física são **pontos de partida para ajuste**. Eles ficam num único arquivo de constantes (`packages/core/src/constantes.ts`) para o Samuel mexer sem caçar no código.

---

## 1. O que é

Futebol 3D arcade com cara de transmissão de TV, para festa entre amigos. Inspiração: Golazo e Final Goal, os jogos de futebol do AirConsole (o celular vira controle e a TV mostra o jogo). Não é simulador: tem que ser fácil de entender em 30 segundos e divertido com gente que nunca jogou.

Princípios, em ordem de importância:
1. **Responder ao dedo.** Atraso perceptível entre apertar e o jogador reagir mata o jogo. Tudo na rede existe para reduzir isso.
2. **Ler o jogo de longe.** Quem olha a TV do sofá precisa saber onde está o próprio jogador, com quem está a bola e quanto falta.
3. **Rodar em aparelho comum.** Telão em notebook com vídeo integrado; controle em celular básico Android ou iPhone.
4. **Bonito depois de jogável.** O visual realista entra na F6 por cima de um jogo que já funciona.

Fora do escopo da v1: impedimento, cartões, substituições, câmera em primeira pessoa, narração falada, contas de usuário, ranking global, compra de qualquer coisa.

---

## 2. Papéis e aparelhos

| Papel | Aparelho | Faz | Não faz |
|---|---|---|---|
| **Telão** | TV (navegador da TV ou PC ligado nela), PC, tablet, outro celular | Cria a sala, mostra código e QR, desenha o jogo, toca o som | Não decide nada do jogo |
| **Controle** | Celular | Joystick e botões, mostra o próprio estado (time, número) | Não desenha o campo, não carrega Three.js |
| **Servidor** | Node.js (PC do Samuel ou host) | Salas, física, regras, bots, placar | Não guarda nada em disco na v1 |

- Uma sala tem **até 6 controles** (3 por time, ver 4.1) e **até 8 telões**. Vários telões na mesma sala é o que permite "cada um na sua casa": cada amigo abre um telão no PC dele e joga com o celular.
- A sala tem um **líder** (antes chamado Dono): um celular que escolhe times, modo e duração, como o "controle mestre" do AirConsole. O primeiro controle que entra é o líder provisório; o **PC** (o telão que criou a sala) pode escolher outro a qualquer momento, e o líder também pode passar a liderança. Se o líder sair (a vaga dele vence, 30 s), o PC tem 15 s para escolher o novo; passado o prazo, ou sem PC conectado, o celular conectado mais antigo assume. A tela avisa quem virou líder. O líder e o PC podem **pausar** a partida: tudo para (inclusive o relógio) até alguém retomar, e o que os jogadores apertarem enquanto está pausado não vale ao voltar. A pausa feita pelo PC só o PC retoma (a não ser que ele fique 30 s sem sinal: aí o líder também retoma); a do líder, os dois. Na pausa os prazos da sala também param (a vaga de 30 s de quem caiu e os 15 s do PC para escolher o líder), para um celular que dorme numa pausa longa não perder a vaga. Se nem o PC nem o líder estiverem conectados por 30 s, o jogo retoma sozinho. O líder (☰ no celular) e o PC (☰ Menu ou Esc) têm um **menu** com Pausar/Retomar e Acabar a partida (volta ao lobby, depois de pedir confirmação; o resultado não conta no campeonato). O líder e o PC podem **expulsar** um jogador da sala: ele sai na hora (na partida o jogador dele vira bot) e o aparelho dele fica bloqueado até a sala fechar; quem limpar os dados do navegador ou usar aba anônima volta (é o combinado para um grupo de amigos). O líder e o PC podem **perdoar** um removido (o aparelho dele volta a poder entrar) e **trancar a sala**: trancada, o QR e o link somem, quem ainda não é da sala recebe "sala trancada" mesmo sabendo o código, quem já estava e caiu volta, o aparelho removido continua barrado, e o telão que só assiste continua entrando. Qualquer jogador abre o menu (☰) para **convidar** (código e link para compartilhar; o PC mostra o QR); só o líder e o PC veem a lista de jogadores com Expulsar e Perdoar. O menu existe no lobby e na partida.
- O telão que criou a sala é o **Telão principal** (é o único que toca o som de torcida por padrão, para não ecoar quando estão todos juntos). Os outros telões podem ligar o som manualmente.
- O telão que criou a sala é também **o PC (telão mestre)**: recebe uma chave que o navegador do PC guarda, então recarregar a página não tira o controle dele. O PC tem a última palavra: escolhe o líder e faz o que o líder faz. Os telões dos amigos (que só digitaram o código) apenas assistem e não conseguem mandar nada; um telão sem a chave não vira mestre nem se o PC cair.

---

## 3. Fluxo de telas

### 3.1 Telão
1. **Início:** logo "Brasilero 3D", botão grande "Criar sala", botão menor "Assistir uma sala" (digitar código).
2. **Lobby:** código da sala gigante (4 letras), QR grande, link curto por extenso. Duas colunas, Casa e Visitante, com o escudo (se houver) e a cor de cada clube, os apelidos dos humanos e "bot" nas vagas. Mostra o que o líder escolheu (modo, tamanho, duração). Rodapé: "Aponte a câmera do celular para o QR".
3. **Pré-jogo:** 3 segundos com os dois times entrando, placar zerado.
4. **Jogo:** campo 3D, placar no canto superior esquerdo, setas/apelidos em cima dos humanos.
5. **Gol:** "GOOOL" com a sigla e a cor do time, nome de quem fez, replay curto (F6), volta para a saída.
6. **Fim:** placar final, artilheiro, mais assistências, mais desarmes. Botões no celular do líder (e no PC): "Revanche" e "Voltar ao lobby".

### 3.2 Controle
1. **Entrar:** chega pelo QR (já com o código) ou digita o código. Campo "Seu apelido" (até 12 caracteres, salvo no aparelho). Botão "Entrar".
2. **Lobby:** escolher lado (Casa, Visitante, Tanto faz). Botão "Pronto" (só informativo: o telão mostra "3 de 4 prontos" e o líder pode começar a qualquer momento; provisório, ver PROGRESSO). O líder vê também: clube da Casa, clube do Visitante, modo (Campo ou Arena), jogadores de linha por time (3, 4 ou 5), duração (2, 4, 6 ou 8 min), dificuldade dos bots (Fácil, Médio, Difícil) e o botão "Começar" (ativo com pelo menos 1 humano).
3. **Jogo:** o controle (seção 5).
4. **Fim:** resultado resumido. Líder: "Revanche" ou "Lobby".

---

## 4. Regras do jogo

### 4.1 Times e vagas
- Cada time tem **1 goleiro (sempre bot na v1)** e **N jogadores de linha**, N escolhido pelo líder (3, 4 ou 5). Padrão: 5.
- Cada time tem **no máximo 3 humanos** (constante `PARTIDA.maxHumanosPorTime`, decisão do Samuel na G1; mudou de 5). Quem tenta entrar num lado cheio recebe o erro `LADO_CHEIO` e continua sem lado. Como cada sala tem no máximo 6 controles, mais gente assiste por um telão.
- Os jogadores de linha por time (N) seguem 3, 4 ou 5, como o líder escolher; os 3 humanos de um time cabem em qualquer N. **O que não é humano é bot.**
- **Cada humano controla exatamente UM jogador de cada vez, e dois humanos nunca controlam o mesmo** (ver 4.8). Os humanos não "têm uma vaga": o controle muda de jogador durante a partida, estilo FIFA.
- "Tanto faz" é distribuído para equilibrar o número de humanos.
- Humano que entra com a partida rolando **assume um bot** de um time com menos de 3 humanos (o companheiro livre mais perto da bola). Humano que cai da conexão tem a vaga guardada por 30 s; nesse tempo um bot joga por ele.

### 4.2 Modos
- **Campo (padrão):** linhas de verdade. Bola que sai vira lateral, escanteio ou tiro de meta.
- **Arena:** paredes de 1 m em volta do campo (a bola quica nelas), sem lateral e sem escanteio. Mais caótico, bom para 1 contra 1.

### 4.3 Tamanho do campo (escala com N)
| N de linha | Campo (comprimento x largura) | Gol (largura x altura) | Área do goleiro (largura em Z x profundidade em X) |
|---|---|---|---|
| 3 | 44 x 28 m | 5,0 x 2,0 m | 10 x 6 m |
| 4 | 52 x 33 m | 5,5 x 2,1 m | 11 x 7 m |
| 5 | 60 x 38 m | 6,0 x 2,2 m | 12 x 8 m |

Eixo X = comprimento (gol da Casa em X negativo), eixo Z = largura, eixo Y = altura. Unidade: metro.

### 4.4 Partida
- Duração: 2, 4, 6 ou 8 minutos de jogo corrido (o relógio para na comemoração e nos reinícios, ver abaixo). Quando zera, o apito final soa na hora. Sem intervalo na v1.
- Saída de bola no começo e depois de cada gol: bola no centro, cada time no seu campo, quem sofreu o gol sai jogando. O jogo só "solta" quando o jogador da saída toca na bola ou após 3 s.
- Empate no fim: termina empatado (opção futura: gol de ouro).
- Relógio para durante comemoração de gol e reinícios.

### 4.5 Reinícios (modo Campo)
- **Lateral:** a bola passou inteira pela linha lateral. Reinicia com o time que **não** tocou por último. A bola vai para o ponto de saída; o jogador mais próximo do time que cobra (humano tem preferência) desliza até lá em até 1 s. A cobrança é um passe (PASSE) ou lançamento (segurar PASSE) feito com a mão, ou automática depois de 5 s.
- **Linha de fundo:** se o último toque foi do atacante, **tiro de meta** (o goleiro bot repõe). Se foi do defensor, **escanteio** (cobrança com PASSE ou CHUTE; automática em 5 s).
- Durante um reinício, adversários ficam a pelo menos 4 m da bola.
- **Sem impedimento.**

### 4.6 Faltas (simples)
- Só existe uma falta: **carrinho que acerta o jogador antes da bola**. Vira tiro livre para o time que sofreu, no lugar da falta, adversários a 5 m. Se for dentro da área do goleiro, vira tiro livre na linha da área (sem pênalti na v1).
- O líder pode desligar as faltas no lobby (opção "Faltas: Sim/Não").

### 4.7 Gol
A bola cruza a linha do gol inteira, entre as traves e abaixo do travessão. Registra quem fez (último toque do time que marcou) e quem deu a assistência (toque anterior do mesmo time, até 6 s antes). Gol contra conta para o adversário e aparece como "contra".

### 4.8 Qual jogador eu controlo (G1, estilo FIFA)
Regras, da mais forte para a mais fraca. O goleiro nunca é controlado por humano.
1. **Time com a bola:** o humano controla quem está com ela. Se há vários humanos no time, quem já controla o portador continua; se nenhum humano o controla, o **primeiro da fila** assume. Na cobrança de um reinício do time, quem vai cobrar conta como portador.
2. **Passe:** assim que o passe sai, o controle vai para quem recebe. Com mais de um humano no time existe uma **fila rotativa** dos humanos: o humano que passou vai para o fim da fila e o primeiro da fila assume o bot que recebe. Se quem recebe já é controlado por outro humano, ele continua com esse humano e a fila não muda. Com um humano só, é sempre ele.
3. **Sem a bola** (bola solta ou com o adversário): o humano controla o companheiro livre mais perto da bola, com **histerese** (só troca se o outro estiver pelo menos 2,5 m mais perto) e uma pausa de 0,6 s depois de cada troca, para não ficar trocando toda hora.
4. **CHUTE sem a bola** troca à mão para o companheiro livre mais perto da bola (que não seja o atual); depois da troca à mão não há troca sozinha por 1,5 s.
5. **Queda e volta:** quem cai da conexão sai da fila e o jogador dele vira bot; ao voltar, entra no fim da fila e recebe o companheiro livre mais perto da bola. Quem entra no meio da partida também entra no fim da fila.
6. Gols, assistências e desarmes são creditados ao **humano** (pelo nome), não ao jogador que ele controlava.
Todos os números (2,5 m, 0,6 s, 1,5 s) ficam em `constantes.ts` (`TROCA`).

---

## 5. Controle (celular)

### 5.1 Layout
- Pensado para o celular **deitado**. Em pé também funciona (joystick embaixo à esquerda, botões embaixo à direita), com um aviso pequeno "Fica melhor deitado".
- **Lado esquerdo inteiro = joystick gigante e FIXO (H8.1):** a base fica sempre no centro da metade esquerda da tela (embaixo da faixa de cima), com o diâmetro de 82% do menor lado dessa área (num celular deitado de 740 x 360 são uns 256 px), e **nunca some nem muda de lugar**. O dedo pode encostar em qualquer ponto da metade esquerda; só o botão interno (40% da base) se mexe, acompanhando o dedo até o fim do curso (o raio da base menos o do botão). Zona morta de 10% e força de 0 a 1 como antes (a inclinação decide andar ou correr). Antes (R0 a H7) era dinâmico: aparecia onde o dedo encostava, com raio de 60 px. Os números ficam em `CONTROLE.joystick`.
- **Lado direito = 2 botões grandes:** CHUTE (o maior) e PASSE. Cada um com pelo menos 72 px. (H3: o botão CORRER foi removido; ver 6.2.)
- Topo: faixa com a cor do time, número do jogador, apelido e, quando estiver carregando chute, a barra de força. (H3: sem a barra de energia.)
- Os rótulos mudam conforme a situação:

| Situação | CHUTE | PASSE |
|---|---|---|
| Com a bola | Chute (segura = força) | Toque = passe rasteiro, segura = lançamento |
| Sem a bola | Trocar de jogador | Bote (toque); segurar 0,3 s vira Carrinho (provisório) |
| Cobrando lateral | (desligado) | Toque = passe, segura = lançamento |
| Cobrando escanteio / falta | Cruzamento forte | Toque = passe curto, segura = cruzamento |

### 5.2 Comportamento
- Multitoque obrigatório: mover com o polegar esquerdo e chutar ou passar com o direito ao mesmo tempo. (H3: a velocidade do jogador segue a inclinação do joystick; não há botão de correr.)
- Bloquear zoom, seleção de texto, menu de toque longo e rolagem da página.
- Feedback: em Android, vibração curta (10 a 25 ms) ao chutar, passar, roubar a bola e sofrer falta. **iPhone não tem vibração em site** (limitação do iOS, ver DECISOES D7): o feedback no iPhone é visual (o botão "afunda" e pisca). **H8.1:** o joystick vibra 10 ms ao encostar o dedo e 8 ms uma vez ao chegar na borda do curso (Android, sem erro onde não há suporte); em todos os aparelhos a base acende enquanto há um dedo e ganha um destaque dourado na borda.
- **O ☰ do menu e a tela de pausa ficam por cima do joystick e têm os toques deles (H8.1).** O ☰ reage ao soltar do dedo (`pointerup`), porque com outro dedo já no joystick o navegador não gera `click`. Ao abrir o menu ou pausar, o joystick é solto e o servidor recebe o comando parado na hora (sem esperar o "ainda estou aqui" de 1 s).
- Manter a tela acesa durante o jogo (Wake Lock, com aviso se o aparelho não suportar).
- Se a conexão cair: tela "Reconectando..." e tentativas automáticas; ao voltar, o mesmo jogador.

### 5.3 Envio de comandos
Ver `PROTOCOLO.md`. Resumo: o controle manda um pacote de 7 bytes (direção em 256 passos, força do joystick em 16 níveis, botões seguros e a última ação com a força medida no próprio celular). Apertar ou soltar botão sai na hora; mudança só de joystick sai no máximo 30 vezes por segundo; sem mudança, um "ainda estou aqui" por segundo.

---

## 6. Física (servidor, `packages/core`)

Física própria, simples e ajustável. Não usar motor de física pronto na v1 (motivo em DECISOES D4). Passo fixo de **1/60 s**.

### 6.1 Bola
| Constante | Valor inicial |
|---|---|
| Raio | 0,11 m |
| Gravidade | 9,81 m/s² |
| Arrasto do ar | `v -= 0,012 · v · |v| · dt` (por eixo, usando o vetor) |
| Atrito rolando na grama | desacelera 1,6 m/s² enquanto toca o chão |
| Quique no chão | restituição vertical 0,55; perde 15% da velocidade horizontal a cada quique |
| Parou | abaixo de 0,05 m/s zera |
| Trave e travessão | cilindros de raio 0,06 m, restituição 0,6 |
| Paredes (modo Arena) | restituição 0,7 |
| Curva (efeito) | H2: `giro` (rad/s) que gira o rumo da velocidade horizontal sem mudar a rapidez (não é Magnus de verdade, é o mínimo): decai devagar no ar (constante de 2 s) e depressa no chão (0,25 s), perde 40% a cada quique e 80% na trave. Só os chutes com efeito levam giro; zera ao dominar, espalmar e a cada passe |

### 6.2 Jogador
| Constante | Valor inicial |
|---|---|
| Raio de colisão | 0,4 m (círculo no plano XZ) |
| Velocidade máxima (H3) | **7,6 m/s**; com a bola, 90% disso (6,84). Antes da H3: 6,5 andando e 8,2 na arrancada (botão CORRER). Todos correm sempre, humanos e bots |
| Velocidade pela inclinação (H3) | fração da velocidade máxima = curva suave (smoothstep) entre inclinação 0,10 (parado) e 0,95 (tudo); meia inclinação anda a ~3,5 m/s, o que dá para conduzir a bola devagar |
| Aceleração / freada | H3, com a velocidade 7,6: 21 m/s² ao longo do movimento, freada de 32,7 m/s² (39,8 ao soltar o joystick) e aceleração **lateral** de 35,1 m/s² para virar (H2: 18 / 28 / 34 / 30 com a velocidade 6,5; escalei pela razão das velocidades para o chão não voltar a ficar "no sabão") |
| Giro | até 720°/s (o corpo vira suave, a direção do movimento responde na hora) |
| Colisão entre jogadores | empurrão proporcional (massas iguais); goleiro conta como 1,3 |

### 6.3 Domínio e condução
- Um jogador **domina** a bola quando ela está a menos de 0,7 m do centro dele, abaixo de 0,6 m de altura e com velocidade relativa abaixo de 14 m/s (tem que ser maior que a velocidade com que um passe chega; bola mais rápida que isso quica no jogador, como um bloqueio).
- Com domínio, a bola é conduzida **à frente** do jogador: alvo a 0,55 m na direção do movimento, puxada por uma mola com amortecimento, com um "toque" (pequeno impulso extra) a cada 0,35 s quando ele corre. Isso dá cara de drible sem a bola grudar no pé.
- Disputa: se dois jogadores de times diferentes estão em condição de domínio, fica com quem está mais perto do alvo de condução; empate, fica com quem já tinha.
- Depois de chutar ou passar, o próprio jogador não pode dominar por 0,25 s.
- **Recepção (H1, provisório):** uma bola solta que chega perto do pé de um jogador **controlado por humano** (até 1,6 m do centro dele, abaixo de 0,9 m de altura e a menos de 22 m/s em relação a ele) é amortecida e puxada para o ponto de condução durante 0,2 s, com uma animação curta de amortecer. É só força na bola (a velocidade dela em relação ao jogador é amortecida e uma aceleração a empurra para o pé): nada de teleporte, a física continua mandando, e depois vale o domínio de sempre. Não atua com a bola alta, rápida demais, que se afasta (chute do próprio jogador) ou já dominada por alguém; recarga de 0,7 s. Os bots seguem só o domínio de antes. Valores em `RECEPCAO` (`constantes.ts`).

### 6.4 Passe
- **Toque em PASSE (com a bola):** procura um companheiro num cone de 60° na direção do joystick (ou da frente do jogador se o joystick estiver solto). Nota de cada candidato = alinhamento com a direção (peso 0,6) + distância ideal de 8 a 18 m (peso 0,25) + linha livre de adversários (peso 0,15). Escolhe o de maior nota. Sem candidato, passa reto na direção. (H3: o passe do **humano** usa o cone de 80° e, sem ninguém no cone, vai para o companheiro **mais perto da direção** do joystick; ver "Passe H3" abaixo.)
- Velocidade rasteira (H3): `limitar(10 + 1,0 · distância, 12, 22)` m/s (era `6 + 0,9 · d`, de 8 a 16), mirando a posição **prevista** do companheiro (adiantar pelo tempo de viagem).
- **Segurar PASSE mais de 0,25 s:** lançamento por cima para o companheiro mais avançado no cone, com velocidade vertical 5 a 9 m/s conforme a distância.
- Passe de bot e de humano usam a mesma função.
- **Ajuda de mira do humano (H1, refeita na H3):** o ponto de encontro é calculado com o tempo de voo da bola (a mesma desaceleração da física: atrito e arrasto, agora com o amortecimento do passe) e a velocidade do companheiro, refinado em 3 passos e mantido dentro das linhas do campo. A ajuda é **a mesma em todas as dificuldades** (`PASSE.ajuda`: cone de busca de 80° em volta do joystick e mira 100% no ponto de encontro). Com o **joystick solto**, o jogo escolhe o companheiro **mais à frente e livre** de adversários (nota por avanço, linha livre e distância ideal) em vez do mais alinhado com o corpo. Só o passe do humano leva a ajuda de escolha (bots e cobrança automática usam o próprio cone e o erro da dificuldade deles).
- **Passe H3 (a bola "segue" o receptor):** enquanto o passe rasteiro está no ar, a bola perde só 55% da desaceleração normal (`PASSE.desaceleracaoFator`); no **último terço** do trajeto a direção dela gira devagar em direção ao receptor (no máximo 2,4 rad/s, com subida suave; nada de teleporte, a rapidez não muda) e a correção **para** assim que qualquer jogador toca na bola (domínio, bote, defesa, corpo de adversário) ou a bola bate na trave. O **receptor pretendido**, humano ou bot, recebe com a recepção reforçada (`RECEPCAO_PASSE`: raio 2,4 m, até 32 m/s, amortece em 0,045 s, puxa a 60 m/s²), e o bot receptor corre ao encontro da bola. O lançamento por cima não segue (é balístico) mas também tem a recepção reforçada.
- **Mira visível (H1):** enquanto PASSE está apertado com a bola, o telão põe um anel (branco no passe rasteiro, amarelo no lançamento) no companheiro que receberia a bola, com uma linha até ele, e o celular de quem passa mostra "Passe para #N" (ou "Lançamento para #N" depois de 0,25 s). Some ao soltar.

### 6.5 Chute
- **Segurar CHUTE** carrega a força de 0 a 1 em 0,8 s. Soltar chuta. Toque rápido = chute fraco (0,15).
- Velocidade: `14 + 16 · força` m/s.
- Direção: a do joystick. **Mira assistida:** se a direção aponta para a região do gol (até 25° para fora da trave), puxa até 12° para dentro do gol.
- Altura: velocidade vertical `1 + 5 · força` m/s.
- Erro: ângulo aleatório (semente do jogo) de até 2° normal; até 7° com força acima de 0,9.
- **Tipo do chute (H2, provisório):** o jogador aperta um botão só (CHUTE com a bola) e o **servidor escolhe o tipo** pelo lance, quando o chute aponta para o gol (dentro da margem da mira assistida) e o jogador está a até 32 m. Toque rápido (carga abaixo de 0,3) continua o chute fraco de sempre; bots, voleio, escanteio e falta não mudam. Todos os números em `TIPO_CHUTE` (`constantes.ts`).
  - **Canudo:** reto e forte (força mínima 1), perto do gol com o ângulo aberto (abertura do gol de 26° ou mais, até 20 m).
  - **Chapada:** chute com efeito, para ângulo fechado perto do gol (abertura abaixo de 18°, até 20 m): a bola sai por fora e curva para dentro, até um canto do gol (o lado para onde o chute apontava).
  - **Trivela:** meio forte e meio com efeito (curva de 14°), para o lado CONTRÁRIO ao da chapada: ângulo médio (18° a 26°) até 24 m, ou ângulo aberto a mais de 10 m com adversário a menos de 2,5 m.
  - **Cavadinha:** chute leve que encobre o goleiro, só quando há jogador livre (sem adversário a 2,5 m), perto do gol (6 a 16 m) **e uma trajetória que passe acima do alcance do goleiro e ainda entre sob o travessão**, considerando que ele recua para a linha enquanto a bola voa. Contra o goleiro de hoje isso só é viável com ele a 7 m ou mais da linha, então na prática quase nunca aparece (ver PROGRESSO).
  - Mais longe (acima de 20 m com o gol fechado) ou sem lance de gol: o chute reto de sempre. (H4: o telão **não** mostra mais o nome do tipo; o servidor continua escolhendo.)
  - **Chute de muito longe (H4):** de 30% a 60% do comprimento do campo (18 a 36 m no campo de 60 m) o efeito sobe suave: a bola perde até 15% da velocidade e ganha até ±12° de erro (`CHUTE.longe`). **Ajuda de mira do humano (H4):** com o chute apontando para o gol o erro sorteado é multiplicado por 0,8 (`CHUTE.ajudaGol`). Com o goleiro 1,2 m ou mais fora da linha, o ângulo fechado perto do gol vira chute reto em vez de chapada.
- **Voleio:** se a bola estiver ao alcance (menos de 1 m na horizontal e entre 0,6 e 1,6 m de altura), CHUTE dispara na hora, sem carregar, força 0,7.
- Cabeceio: F6 (só animação muda; a física é a do voleio com bola acima de 1,6 m até 2,2 m).

### 6.6 Defesa
- **Bote (PASSE sem a bola):** avanço curto de 0,25 s a 9 m/s em direção à bola. Se a bola fica a menos de 0,8 m durante o avanço, rouba (passa a dominar). Recarga de 0,8 s.
- **Carrinho (segurar PASSE por 0,3 s sem a bola, depois do bote; provisório, era o CHUTE sem a bola):** deslize de 1,0 s começando a 9 m/s e freando até parar. Se encosta na bola, a bola sai na direção do carrinho a 8 m/s. Se encosta num adversário **antes** da bola: falta (se ligada) e o adversário cai por 1,2 s. Quem deu o carrinho fica no chão 0,8 s depois do deslize. Recarga de 1,5 s.
- Jogador caído não domina a bola nem colide.

### 6.7 Goleiro (bot)
- Fica sobre a linha entre a bola e o centro do gol, adiantado de 0,5 a 3 m conforme a distância da bola, sem sair da área.
- Prevê a trajetória do chute (simulando a bola alguns ticks à frente com a mesma física). Se ela entra no gol dentro do alcance (2,2 m para os lados, 2,4 m de altura com salto), mergulha depois de um **atraso de reação** (Fácil 0,30 s, Médio 0,22 s, Difícil 0,15 s).
- Encaixa se a bola chega abaixo de 18 m/s; acima disso, espalma para o lado. Chance de falhar pequena e ligada à dificuldade.
- **H4, mergulho:** só mergulha quando a bola chega em até 0,53 s (a duração do mergulho mais uma folga); antes mergulhava logo ao ver o chute e já estava no chão quando a bola passava.
- **H4, segurar:** bola abaixo de 18 m/s (relativa a ele) é segurada, inclusive no mergulho, e fica nas mãos sem rebote; acima disso continua sendo espalmada.
- **H4, com a bola:** vira de costas para o adversário mais perto; bote e carrinho não tiram a bola dele. **Mãos** (defesa ou bola solta): lança por cima em até 1,2 s no companheiro livre (sem adversário a menos de 4 m) mais próximo, entre 7 e 42 m e fora do meio na frente do gol; sem ninguém livre, lança a 30 m à frente e perto da lateral, nunca para o centro. **Regra de jogo, não física:** o receptor do lançamento domina com certeza (humano ou bot) e o adversário não toca na bola durante o voo. **Pés** (bola recuada, tiro de meta): em até 0,8 s, passe rasteiro seguro ao companheiro livre mais próximo ou chutão para longe; nunca dribla.
- **H4, bola recuada:** se o último golpe de pé na bola foi de um companheiro do goleiro e ninguém mais tocou depois, ele não mergulha, não espalma e não pega com a mão: se alinha, domina com o pé (recepção reforçada) e joga de pé.
- **H4, saída no 1 contra 1:** sozinho com o atacante que traz a bola a até 20 m do gol, avança de 2 m (atacante a 20 m) a 4 m (13 m) e volta a 2 m com o atacante colado na área (7 m); com a bola chegando não recua. A velocidade dele não muda (`GOLEIRO.saida`).

### 6.8 Bots de linha
- **Formação** por N (posições base em fração do campo, deslocadas pela posição da bola):
  - N=3: 1 zagueiro, 1 meio, 1 atacante
  - N=4: 2 zagueiros, 1 meio, 1 atacante
  - N=5: 2 zagueiros, 2 meios, 1 atacante
  Humanos não seguem formação; bots preenchem as posições que sobram, escolhendo pela proximidade.
- **Estados:** posicionar (ir para a posição base deslocada), pressionar (o bot mais perto da bola do time vai nela; o segundo mais perto fecha a linha de passe), com a bola (conduzir para o gol; passar se tiver adversário a menos de 2 m na frente e companheiro com nota boa; chutar se estiver a menos de 18 m do gol com ângulo aberto).
- **Dificuldade** (G2): muda o tempo de reação (0,35 / 0,22 / 0,12 s), a precisão do passe e do chute, a **velocidade** do bot (88% / 96% / 100% da velocidade máxima), o **alcance** do bote (1,2 / 1,5 / 1,7 m do portador), a **frequência** do bote (14% / 22% / 32% por decisão), a **antecipação** com que persegue a bola (interceptar onde ela vai estar: 0,2 / 0,4 / 0,6 s à frente) e a **mira** do bote (onde a bola vai estar). Qualquer bot sem a bola dá o bote se o portador adversário passar ao alcance, não só o que pressiona. Todos os números estão em `constantes.ts` (`BOT`).
- Bots são previsíveis o suficiente para humanos explorarem. Divertido vence realista.

### 6.9 Aleatoriedade
Todo sorteio (erro de chute, falha do goleiro, decisões dos bots) usa um gerador com semente por partida (por exemplo, mulberry32). Testes rodam com semente fixa e dão sempre o mesmo resultado.

---

## 7. Telão (visual)

### 7.1 Câmeras (trocar com a tecla C ou tocando no ícone)
- **TV (padrão):** lateral alta como transmissão, com a câmera no lado +Z olhando para -Z (assim +X é a direita da tela e a Casa fica à esquerda; a Aérea mantém a mesma orientação, "cima da tela" = -Z), segue a bola com suavização, abre o zoom quando os jogadores se espalham e fecha quando se juntam. Nunca corta o jogador com a bola.
- **Aérea:** de cima, campo inteiro. Boa para tablet ou celular como telão.
- **Atrás do gol:** só em replays (F6).

### 7.2 Leitura de jogo
- Em cima do jogador que cada **humano controla agora**: apelido + seta na cor do time + anel no chão na cor do time (o apelido anda junto quando o controle muda de jogador). Em cima do bot: o número da camisa. O celular pisca a faixa de cima quando o controle muda de jogador.
- Anel no chão sob quem está com a bola.
- **Sombra da bola sempre visível** (é o que deixa calcular altura na TV).
- Indicador de borda: se um humano sair do enquadramento, seta na borda da tela.
- Placar estilo TV: sigla e cor dos dois clubes, gols, relógio.

### 7.3 Realismo (F6)
- Jogadores 3D (G3: **feitos por código**, sem modelo, textura ou animação de terceiros) em peças articuladas de baixo polígono (cabeça, tronco, calção, coxa, canela, chuteira, braço e antebraço) desenhadas com InstancedMesh, com as animações (parado, corrida, arrancada, chute, passe, carrinho, queda, comemoração, goleiro parado, goleiro mergulho, cabeceio, cobrança) escritas como poses por conta, com transição suave entre elas e a cadência da corrida calculada a partir da velocidade real (o pé de apoio anda para trás à velocidade do jogador: sem "patinar"). O modo leve e `?capsula=1` voltam para cápsulas. A camisa leva o padrão do clube pelo mesmo shader da F5. O número nas costas não foi feito (o número fica em cima do bot).
- Gramado com faixas de corte, linhas brancas, rede do gol que mexe quando a bola entra.
- Estádio: arquibancadas, torcida com as cores dos dois times (instanciada, barata), refletores, céu de noite.
- Luz com sombras, cores fortes de TV.
- Replay do gol: guarda os últimos 6 s de snapshots no telão e reproduz em câmera lenta de outro ângulo.
- **Modo leve automático:** se o telão ficar abaixo de 45 fps por 3 s seguidos, desliga sombras, torcida 3D e pós-processamento. Também dá para forçar no menu.

### 7.4 Metas de desempenho
- Telão: 60 fps em notebook com vídeo integrado a 1080p no modo normal; nunca abaixo de 30 no modo leve.
- Download inicial do telão: até 15 MB com modelos. Controle: até 300 KB (não pode importar Three.js).
- Menos de 300 draw calls no modo normal.

---

## 8. Som (F7)
Sons gerados por código com Web Audio (mesmo esquema que o Jarvis já usou em projetos anteriores): chute (grave curto), passe (mais leve), apito, torcida de fundo (ruído filtrado que sobe quando a bola chega perto do gol), "uuuh" de quase gol, explosão no gol. Botão de mudo no telão. Navegadores só liberam áudio depois de um toque/clique: o botão "Criar sala" já serve para isso.

---

## 9. Times, uniformes e escudos

### 9.1 Dados
`guia-claude-code/dados/times.json` traz 12 clubes brasileiros com nome oficial, nome curto, sigla de 3 letras, cidade e duas cores. Copiar para `packages/core/src/dados/times.json`. As cores são aproximadas; o Samuel ajusta.

Campos de cada time:
```json
{
  "id": "vasco",
  "nomeOficial": "Club de Regatas Vasco da Gama",
  "nome": "Vasco",
  "sigla": "VAS",
  "cidade": "Rio de Janeiro, RJ",
  "cores": { "primaria": "#111111", "secundaria": "#F2F2F2" },
  "camisa": { "padrao": "liso", "cor1": "primaria", "cor2": "secundaria" },
  "reserva": { "padrao": "liso", "cor1": "secundaria", "cor2": "primaria" },
  "calcao": "primaria",
  "meiao": "primaria"
}
```

Os campos `cor1`, `cor2`, `calcao` e `meiao` aceitam o nome de uma das cores do clube (`primaria`, `secundaria`, `terciaria`) ou um hexadecimal direto (`"#F2F2F2"`). O arquivo é um objeto com a lista em `times` e um campo `_leia` com instruções para o Samuel (ignorar no código).

### 9.2 Padrões de camisa
Padrões disponíveis (desenhados por shader, ver ARQUITETURA 6.3): `liso`, `listras-verticais`, `listras-horizontais`, `faixa-diagonal`, `faixa-horizontal`, `metade-vertical`, `mangas-contraste`. Os dados vêm com `liso`; **o Samuel escolhe o padrão de cada clube editando o JSON** (guia manual explica).

### 9.3 Conflito de cores
Se a cor da camisa da Casa e a do Visitante forem parecidas (diferença de cor ΔE abaixo de 25, em Lab), o Visitante usa a `reserva`. Se ainda conflitar, o Visitante usa branco ou preto, o que contrastar mais. A comparação usa a `cor1` das duas camisas.

**Goleiros** usam cor fixa de contraste, definida em `constantes.ts`: Casa amarelo `#E6D800`, Visitante laranja `#FF7F11` (provisório, ver PROGRESSO).

### 9.4 Escudos
- O jogo **não traz nenhum escudo**. O Claude Code **não baixa logos da internet**.
- Se existir `apps/web/public/escudos/<id>.png`, o jogo usa no lobby, no placar e na tela de gol. Se não existir, desenha um distintivo neutro: círculo com a sigla nas cores do clube.
- Tamanho recomendado: 256 x 256 px, PNG com fundo transparente.

### 9.5 Nomes
- Humanos usam o apelido.
- Bots usam nomes fictícios sorteados de `dados/nomes-bots.json` (primeiro nome + sobrenome), com número de camisa. Não usar elencos reais.

---

## 10. Itens futuros (F8, só se o Samuel pedir)
Campeonato entre amigos (tabela de pontos corridos na memória do servidor), estatísticas por jogador, goleiro humano, cabeceio com botão, chute com efeito (curva), modo "celular único" (o celular é controle e telão ao mesmo tempo, com botões por cima do jogo), telão "segue meu jogador" vinculado a um controle, número e apelido nas costas da camisa, chuva, pênalti, gol de ouro.
