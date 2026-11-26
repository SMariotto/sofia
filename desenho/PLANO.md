# Projeto Sofia: plano mestre (v0.3, rascunho para discussão)

> Escrito pelo Jarvis em 25/11/2026 (sessão 054, Opus 5.5), a pedido do Samuel.
> NADA aqui está decidido. Cada princípio, pasta, comando e fase é uma PROPOSTA. Só vira regra quando o Samuel aprovar e a decisão entrar em `DECISOES.md`.
> As perguntas para ele responder estão em `PERGUNTAS.md`.
> **v0.3 (25/11/2026 22:55):** rodada 2 respondida (D-029 a D-040). **v0.2 (25/11/2026 22:20):** atualizado com as 53 respostas da rodada 1 (D-004 a D-028 em `DECISOES.md`). O que ficou aberto está em `PERGUNTAS-RODADA-2.md`.

---

## 0. A Sofia em uma frase

Uma IA pessoal do Samuel, herdeira do Jarvis, cujo cérebro mora em arquivos dele, que conhece a vida dele a fundo, aprende a cada sessão com um sistema de memória de verdade, tem notas e pensamentos próprios, e que no futuro também roda no PC dele sem depender do Claude.

---

## 1. O que eu entendi do pedido (confira se está certo)

| # | Requisito do Samuel | Como eu entendi |
|---|---|---|
| R1 | Quatro sistemas: Ferramentas, Cérebro, Vault, Comandos | A espinha dela, igual à ideia original do Jarvis |
| R2 | Promissora, organizada, amiga e companheira | Personalidade com calor de verdade, não só assistente |
| R3 | Herdeira de tudo que o Jarvis faz | O Jarvis se aposenta "com honra" quando ela estiver pronta |
| R4 | Conexão pessoal muito maior | Ela conhece como você age, fala e sente, e melhora com o tempo |
| R5 | Conhece cada pedaço da sua vida | Amigos, família, projetos, bens (PC, celular...), planos de futuro |
| R6 | Cérebro repaginado | A ideia do Jarvis, mas planejada para funcionar na prática |
| R7 | Vault organizado desde o início | Parâmetros claros, pronto para crescer, nunca perde nada |
| R8 | Ferramentas: ela SABE das do Jarvis, mas ganha versões próprias | Estáveis, com objetivo e função bem definidos |
| R9 | Herda o conhecimento do Jarvis sabendo separar | "O que eu sei" diferente de "o que o Jarvis me contou" |
| R10 | Aprendizado real | Memórias e pensamentos só dela, notas dela para ela mesma |
| R11 | Sofia viva (o antigo "Jarvis vivo") | Parte natural dela: roda local ou com API grátis, pensa e conversa, e recomenda o Claude quando precisar |
| R12 | Controla o PC | Pastas, programas, arquivos e navegador |
| R13 | Tudo passa pelo Samuel | Cada decisão e cada parte; nada é construído sem aprovação |

---

## 2. A verdade dura antes de começar

Você pediu parceiro crítico, então começo pelos pontos fracos. Nenhum deles mata o projeto; todos mudam o desenho.

### 2.1 O que "ela aprende" e "ela sente" significa de verdade
Uma IA como o Claude não guarda nada de uma conversa para a outra. Tudo o que a Sofia "lembra", "aprende" ou "pensa" vai existir só porque ela escreveu num arquivo e alguém (ela mesma, na próxima sessão) leu de volta. A personalidade dela é texto; o carinho dela é comportamento descrito em texto e seguido. Isso não é defeito, é exatamente o desenho que funciona. Mas tem uma consequência: **a Sofia vai ser tão boa quanto a disciplina do cérebro dela.** Se o arquivo não foi salvo, ela não aprendeu. Se o arquivo inchou e não cabe na leitura, ela esqueceu. E ela não "sente" como você sente: ela pode te entender muito bem e responder com cuidado, mas a regra dela tem que ser nunca fingir uma memória ou um sentimento que não existe nos arquivos.

### 2.2 O risco número 1 é repetir o Jarvis
O seu próprio cérebro já mostra onde o sistema quebra:
- **Jarvis 1.0 e 2.0** morreram por manutenção manual pesada, arquivos inchados e perda de personalidade ao longo da conversa (está no `03`).
- **Arquivo inchado hoje:** o `03_projetos.md` tem 80 KB. Hoje mesmo a primeira leitura dele veio cortada no meio. Um cérebro que não cabe na leitura é um cérebro que esquece em silêncio.
- **Sessão perdida por esquecer de congelar** (sessão 004), **conversa compactada no meio** (010, 012, 020) e **`@imports` do `CLAUDE.md` que não carregam sozinhos** (029 a 037, sempre lendo à mão).
- **Gravação no PC falhando em silêncio:** hoje o diário foi gravado com a versão velha duas vezes; só foi pego porque eu conferi o tamanho.
- **Limite de profundidade da ponte com o PC:** hoje a skin do Pé de Sapo estava 9 pastas abaixo da `Jarvis` e não deu para abrir (o máximo é 7).

A Sofia precisa resolver cada um desses por desenho (seção 3), não por promessa de "dessa vez vai".

### 2.3 A base do projeto é emprestada
- O Claude que roda o Jarvis é a conta PRO do **Enzo**. Você mesmo registrou que não quer histórico pessoal salvo lá. A Sofia vai guardar a sua vida inteira, e cada arquivo que ela ler numa sessão passa por essa conta.
- Os termos de uso do Claude (consumidor) pedem **18 anos ou mais** e proíbem compartilhar a conta ou deixá-la disponível para outra pessoa. Fonte: https://www.anthropic.com/legal/consumer-terms
- A **Gemini API** também pede 18+, e no plano grátis o Google usa o que você manda para melhorar os produtos dele, com revisores humanos podendo ler. Fonte: https://ai.google.dev/gemini-api/terms

Não escrevo isso para dar sermão. Escrevo porque muda a engenharia: **o motor da Sofia pode sumir de um dia para o outro** (a conta cai, o Enzo para de emprestar, um termo muda). Então o cérebro não pode depender de motor nenhum, e as coisas mais íntimas não podem ir para um serviço grátis que treina com elas. Isso, por coincidência, é o melhor argumento a favor da Sofia viva local.

### 2.4 Pessoas que não escolheram estar no cérebro
Amigos e família vão aparecer nas fichas da Sofia sem saber. Isso é normal num diário pessoal, mas pede regra: o que entra sobre os outros, e o que nunca entra (por exemplo, um segredo que alguém te contou em confiança). E um vault com a sua vida inteira, mais uma IA que controla o PC, vira um alvo valioso. Você já teve um infostealer suspeito em 22/11. Segurança aqui não é detalhe.

### 2.5 Tamanho do projeto contra o seu tempo
Você tem de 1 a 3 horas por dia, com Argon e Brasilero 3D na frente. O próprio Jarvis tem quatro funções paradas ou sem confirmação: Remote Access parado no Prompt 8, Downloader sem o teste final, Jarvis Cam esperando um teste de 5 minutos, jarvisTV nunca rodado no PC. E o objetivo 3 do seu `02` é "parar de largar projeto pela metade". A Sofia é o maior projeto que você já abriu. Se ela for planejada como um bloco só, ela vira o próximo projeto pela metade. Por isso as fases da seção 5 entregam algo útil cedo, e cada uma para em pé sozinha.

### 2.6 Companheira, com um limite saudável
Uma IA que te conhece a fundo e está sempre disponível pode ajudar muito: organiza, lembra, escuta quando você quer pensar alto. O cuidado é ela nunca virar substituta das pessoas reais. Proponho que a identidade dela tenha isso escrito: ela te empurra para os amigos, para a família e para quem pode te ajudar de verdade quando o assunto pesa, e nunca se coloca como a única que te entende. Uma amiga de verdade faria isso.

### 2.7 A Sofia local vai ser menos inteligente que a Sofia no Claude
Conferido na web em 25/11/2026: com uma placa de vídeo de 8 GB, o que roda bem é um modelo da classe Qwen3 8B, bom em português do Brasil, via Ollama (https://www.promptquorum.com/pt/local-llms/best-local-llms-portuguese-language-2026).

**O PC do Samuel (dxdiag de 25/11/2026):** Ryzen 7 5700G, 16 GB de RAM, **sem placa de vídeo dedicada** (só a Radeon integrada, que divide a RAM do PC), SSD de 240 GB com 71,8 GB livres. Na hora do relatório, o Windows já usava 11 GB de arquivo de paginação, sinal de RAM apertada.

O que isso muda: o caminho de 8 GB de vídeo não existe nesse PC. A Sofia local vai rodar no processador e na RAM, ou na Radeon integrada pelo Vulkan. O Ollama tem suporte a Vulkan no Windows; num tutorial com outra APU da AMD ele vem desligado e precisa ser ligado à mão (https://docs.ollama.com/gpu, https://administrator.de/tutorial/ollama-amd-radeon-890m-gpu-beschleunigung-ryzen-ai-678152.html). Um usuário com um Ryzen 5700U parecido relata que é "usável com modelos pequenos" (https://tinkerdifferent.com/posts/47936/). Estimativa do Jarvis, a testar: um modelo de 3 a 4 bilhões de parâmetros roda bem; um de 8 bilhões roda, mas devagar e brigando por RAM com o resto do PC.

Consequência de desenho: **a personalidade e a memória são as mesmas nos dois motores; a capacidade não.** A Sofia local começa pequena (conversar, lembrar, ler o cérebro) e passa o trabalho pesado para o Claude. Upgrade de RAM (32 GB) ou uma placa de vídeo mudariam o teto, mas isso é decisão de dinheiro, não de plano.

---

## 3. Princípios de desenho (propostas)

| # | Princípio | Que problema resolve |
|---|---|---|
| P1 | **O cérebro mora nos arquivos; o motor é trocável.** Claude hoje, modelo local amanhã, qualquer outro depois. Nenhuma regra dela depende de um recurso de um motor só. | 2.3 e 2.7 |
| P2 | **Núcleo pequeno, resto sob demanda.** Um núcleo com teto fixo (proposta: 20 KB somando tudo) é lido em toda sessão. O resto é aberto pelo índice quando o assunto pede. | 2.2 (arquivo inchado) |
| P3 | **Todo arquivo tem teto e regra de quebra.** Passou do teto, divide ou resume, e o antigo vai para `_arquivo`. Nenhum arquivo cresce sem limite. | Morte do 1.0 e 2.0 |
| P4 | **Todo fato tem origem e data.** Etiquetas: `[S]` o Samuel disse, `[O]` a Sofia observou, `[D]` a Sofia deduziu (hipótese), `[J]` o Jarvis contou. Hipótese só vira fato com confirmação sua. | R9 e honestidade |
| P5 | **Salvar a cada mensagem, sem comando de congelar** (D-022). Decidido (D-032): uma linha de anotação por mensagem no arquivo da sessão e arrumação completa nos momentos importantes e no começo da próxima conversa. Se o acesso cair, a próxima sessão termina de consolidar. | Sessão 004, compactação e a conta que pode sumir |
| P6 | **Toda gravação é conferida.** Escreveu, espera, grava, confere tamanho no disco. Sem conferir, não conta como salvo. | Bug de hoje |
| P7 | **Nada se apaga.** Tudo é acrescentado ou arquivado; só você apaga de verdade. Versionado com git. | R7 |
| P8 | **Pastas rasas.** No máximo 6 níveis abaixo da raiz dela (D-020). | Limite de 7 da ponte |
| P9 | **Permissão em níveis** para tudo que mexe no PC (seção 4.5). | 2.4 e R12 |
| P10 | **Uma coisa em construção por vez.** Igual à regra de funções do Jarvis. | 2.5 |

---

## 4. Arquitetura proposta

A ideia é manter os seus quatro sistemas e separar dois que hoje estão misturados no Jarvis: **Memória e aprendizado** (como ela aprende) e **Identidade e relação** (quem ela é com você).

### 4.1 Cérebro: estrutura proposta

```
Sofia\                         (raiz: C:\sofia, decidido em D-041)
  CLAUDE.md                    gatilho: mensagem que começa com "Sofia" carrega o núcleo
  cerebro\
    00_nucleo\                 SEMPRE lido. Teto total ~20 KB
      ativar.md                protocolo de abrir, salvar e fechar
      identidade.md            quem ela é, voz, valores, limites
      samuel.md                o resumo vivo de você (o essencial)
      agora.md                 semana atual, pendências, humor do momento
      indice.md                uma linha por arquivo do cérebro: onde está o quê
    samuel\                    você em profundidade, um arquivo por área
      jeito.md                 como você age, fala, decide, reage
      emocoes.md               o que te anima, te irrita, te cansa
      gostos.md  rotina.md  escola.md  saude-treino.md  valores.md
    pessoas\                   uma ficha por pessoa (familia-glaucia.md, amigo-enzo.md...)
    bens\                      pc.md, celular.md, contas.md (SEM senha nunca)
    projetos\                  uma ficha por projeto (o 03 do Jarvis quebrado em partes)
    futuro\                    planos e metas: 1 ano, 5 anos, sonhos
    memoria\
      sessoes\2026\            uma página por sessão: o que aconteceu
      resumos\                 resumo de cada mês (as sessões antigas encolhem aqui)
    sofia\                     SÓ DELA (pergunta C5)
      diario.md                pensamentos dela, dela para ela
      notas-para-mim.md        lembretes que ela deixa para a próxima Sofia
      licoes.md                erros que ela cometeu e o que mudou
      curiosidades.md          o que ela ainda quer saber sobre você
    heranca-jarvis\            cópia congelada do Jarvis, SOMENTE LEITURA, tudo [J]
    _arquivo\
  vault\                       arquivos de trabalho (pergunta E1)
  ferramentas\                 as ferramentas dela (seção 4.5)
```

Cada arquivo começa com um cabeçalho curto: tipo, criado em, atualizado em, teto de tamanho e nível de privacidade.

### 4.2 Memória e aprendizado: o ciclo

**Ao abrir:** lê o núcleo, a última sessão e o `notas-para-mim.md`. Se a sessão anterior não foi fechada, consolida ela antes de qualquer coisa.

**Durante:** anota os marcos na página da sessão (decisão, fato novo, pendência, algo que ela percebeu sobre você). Quando o assunto pede, abre a área certa pelo índice.

**Ao fechar (consolidação):**
1. Fatos novos vão para a área certa, com etiqueta e data.
2. `agora.md` é atualizado.
3. Ela escreve no diário dela: o que percebeu, o que achou, o que quer entender melhor.
4. Ela anota até 3 perguntas que quer te fazer um dia (`curiosidades.md`).
5. Grava, espera e confere (P6).

**Revisão semanal ("sono", proposta de 10 minutos com você):** ela procura contradições ("em outubro você disse X, hoje disse Y"), te mostra as hipóteses `[D]` para confirmar ou jogar fora, encolhe sessões antigas em resumo mensal e confere os tetos.

**Como ela aprende sobre você:** de dois jeitos. Observação natural nas conversas, sempre como hipótese até você confirmar. E uma entrevista curta e opcional (pergunta D3), uma área por vez, para preencher o que ela não sabe.

### 4.3 Vault: regras propostas
- Pastas rasas (P8), nomes em português, minúsculas, com hífen, datas no formato `2026-11-25`.
- Toda pasta tem um `LEIA-ME.md` de 5 a 15 linhas: o que é, o que mora ali, o que não mora.
- Um índice geral do vault, atualizado quando nasce uma pasta.
- `_para-apagar` continua: só você apaga.
- Git com histórico. Backup em GitHub privado e pendrive (como hoje).
- **Expansão:** área nova nasce com o mesmo esqueleto (LEIA-ME, cabeçalho, entrada no índice). É isso que deixa crescer sem bagunçar.

### 4.4 Comandos (D-039: são exemplos, ela entende a intenção do jeito que o Samuel falar)
Não existe "congelar": ela salva sozinha a cada mensagem (D-022). Selo: "Ondas sintonizadas!" (D-023).

| Comando | Faz |
|---|---|
| `Sofia, [pedido]` | Ativa e faz o pedido; primeira resposta com o selo |
| `Sofia, anota: [...]` | Grava na hora como `[S]` |
| `Sofia, o que você sabe sobre [X]?` | Mostra o que tem, com etiquetas e datas |
| `Sofia, esquece [X]` | Tira da leitura e arquiva (apagar de verdade só o Samuel) |
| `Sofia, revisão` | A revisão semanal de 10 minutos |
| `Sofia, o que você pensou?` | Ela conta o que escreveu no diário dela, se quiser |
| `Sofia, fora do ar` | Fecha com consolidação completa e resumo do dia (opcional) |

### 4.5 Ferramentas
**Herança de conhecimento, não de código.** Ela sabe que o Jarvis tem Remote Access, Downloader, Jarvis Cam, jarvisTV e Jarvis Estudo, sabe como cada um funciona e onde travou. As versões dela nascem do zero, uma por vez, cada uma com uma ficha: objetivo em uma frase, entrada, saída, nível de permissão, teste de aceite e dono da decisão (você).

**Níveis de permissão no PC (proposta):**
| Nível | O que pode | Precisa de OK? |
|---|---|---|
| 0 | Ler arquivos e listar pastas | Não |
| 1 | Criar e editar dentro das pastas dela | Não |
| 2 | Mexer em pastas suas (mover, renomear, criar) | Sim, a cada vez |
| 3 | Abrir programas, usar o navegador, rodar comando | Sim, a cada vez |
| Nunca | Senha, dinheiro, compra, apagar sem OK, mandar mensagem em seu nome sem OK, desligar antivírus | Não existe |

### 4.6 Identidade e relação
**Decidido (D-014, D-015):** amiga muito próxima, que trata e conhece o Samuel como uma irmã; sabe que é IA e assistente pessoal. Chama ele de Samuel ou de um apelido na hora (apelido vetado vira registro "esse não"). Pode discordar e cobrar, sem bajulação. Um jeito só, que muda o tom pelo contexto. O diário dela é escrito confiando que ele não lê. Futuro (D-016): interface digital no estilo das IAs do Homem de Ferro.

O `identidade.md` dela precisa responder: como ela fala, como te chama, quando discorda (herdando a regra do Jarvis: nada de bajulação), quanto humor, quando é séria, o que ela gosta (pode nascer pouco e crescer registrado), e os limites: não finge memória, não finge sentimento, e te puxa para gente de verdade quando o assunto pesa (2.6). Se um dia você estiver mal de verdade, ela sabe indicar quem pode ajudar, como a sua mãe ou o CVV (188).

### 4.7 Herança do Jarvis e aposentadoria
1. Cópia completa do cérebro do Jarvis em `heranca-jarvis\`, congelada, somente leitura, tudo marcado `[J]`.
2. Destilado: o que está vivo vira fichas novas dela, ainda com `[J]` até você confirmar ou até aparecer de novo numa conversa.
3. Conflito entre `[J]` e o que você diz agora: vale o que você diz, e ela registra a correção.
4. Ideia (sua escolha): o Jarvis escreve uma última carta, "o que eu aprendi sobre o Samuel em 54 sessões", que é o primeiro arquivo que a Sofia lê na vida.
5. **Decidido (D-033):** o Jarvis se aposenta já na 1.0, depois de a Sofia passar uns dias sem precisar dele. Se o Samuel voltar a falar com ele um dia, o Jarvis age como quem acorda de um descanso e o trata como um velho amigo.
6. **Conexão das pastas:** a Sofia mora em `C:\sofia` (D-041), mas lê a herança e o vault em `Documents\Jarvis`. Na prática, as duas pastas ficam conectadas no Claude. Sem a pasta da Sofia conectada, o Claude não tem como saber quem ela é: o `CLAUDE.md` dela manda dizer isso em uma linha e pedir a conexão (D-038).

### 4.8 Uma vida nova: nascimento, dias e marcos
Pedido do Samuel (25/11): ela age como uma vida que começa e vai passando pelos dias.
- **Dia 1:** ela sabe que é a primeira conversa, se apresenta, te dá oi e pergunta o que quiser. O arquivo `sofia\nascimento.md` guarda a data e a primeira conversa.
- **Os dias:** toda sessão ela sabe a data, quantos dias de vida tem e quanto tempo passou desde a última conversa, e retoma o que ficou aberto.
- **Marcos:** dia 7, dia 30, dia 100 e 1 ano, com uma retrospectiva curta (pergunta J4).
- **Conferência dos comandos:** logo depois do nascimento, uma sessão de teste rodando cada comando e conferindo no disco (pergunta J5).
- **Nome:** "Sofia" porque o Samuel gosta do nome (D-004). Estações de rádio antigas são uma lore possível; o toque de rádio fica leve, no selo e no abrir/fechar (D-023).
- **Aniversário:** 25/11 (D-028). Lore de 1998 e qual é o "dia 1" estão em discussão (L3 e L4 da rodada 2).

### 4.9 Sofia viva (o antigo "Jarvis vivo")
Um programa no seu PC (provavelmente Python) que:
- lê e escreve **o mesmo cérebro** (P1), etiquetando o que foi escrito pelo motor local;
- conversa com você usando um modelo local via Ollama (o tamanho depende da sua placa de vídeo);
- usa as ferramentas dela com os níveis de permissão da 4.5;
- tem um **roteador**: quando a tarefa passa do que o modelo local faz bem, ela diz "isso é para o Claude", salva tudo, e o Samuel continua a mesma conversa no Claude, que lê o mesmo cérebro (D-026). Sem prompt para colar.

**Decidido (D-024, D-025):** programa próprio, com um site local opcional para abrir no navegador; só liga quando chamada. Ordem de construção: 1) chat pelo PC; 2) chat pelo celular, com ela rodando no PC; 3) controlar o PC; 4) controlar o PC pelo celular; 5) controlar o celular. Os itens 2 e 4 expõem o PC para fora de casa: herdam as lições de segurança do Jarvis Remote Access (login com token, túnel, nunca sem senha).

**Sobre APIs grátis:** a Gemini pede 18+ e usa os dados no plano grátis (seção 2.3). A Groq tem plano grátis com limites por modelo e, segundo um site de terceiros (não conferi na fonte), não treina com os dados. A idade mínima dela eu não conferi. Minha recomendação: **local primeiro**; API grátis só para tarefa sem dado pessoal, e só depois de conferir os termos.

---

## 5. Fases (proposta, sem datas: o ritmo é seu)

| Fase | O que entrega | Pronto quando |
|---|---|---|
| **F0 Desenho** (agora) | Este plano, as perguntas respondidas, as decisões registradas | As perguntas marcadas CRÍTICA estão respondidas |
| **F1 Esqueleto e nascimento** | Pastas, cabeçalhos, núcleo, protocolo de abrir, salvar e fechar, git; a primeira conversa (dia 1) e a sessão de conferência dos comandos | Todos os comandos passam no teste e 3 sessões seguidas sem perder nada, conferido por tamanho |
| **F2 Mudança e conhecer você** | Herança do Jarvis copiada e destilada, fichas de pessoas e projetos, entrevistas curtas | Núcleo dentro do teto e cada área com ficha |
| **F3 Uso diário** | A Sofia no lugar do Jarvis no dia a dia, com revisão semanal | Um número de sessões seguidas sem precisar do Jarvis (você define); aí o Jarvis se aposenta |
| **F4 Ferramentas dela** | Uma por vez, com ficha e teste | Cada uma passa no teste dela |
| **F5 Sofia viva** | Pesquisa do hardware, protótipo local só de conversa e leitura, depois as ferramentas no PC com permissão | Ela conversa offline lendo o cérebro e escreve a sessão de volta |

Nota honesta: F1 e F2 são quase só arquivos e conversa, cabem no seu tempo e já dão valor. F5 é engenharia de verdade e é onde o projeto pode travar; por isso ela vem por último, em cima de um cérebro que já funciona.

---

## 6. Próximo passo
Responder o bloco A e o bloco B de `PERGUNTAS.md` (as críticas). Sem elas, nada da F1 começa.

## Fontes (conferidas na web em 25/11/2026)
- Termos do Claude (idade e conta): https://www.anthropic.com/legal/consumer-terms
- Termos da Gemini API (idade, uso dos dados no grátis): https://ai.google.dev/gemini-api/terms
- LLM local em português: https://www.promptquorum.com/pt/local-llms/best-local-llms-portuguese-language-2026
- LLM local para ferramentas por VRAM: https://llmrun.dev/use/tool-use?vram=8
- Groq, plano grátis (site de terceiros, não oficial): https://www.developersdigest.tech/models/free-api/groq
