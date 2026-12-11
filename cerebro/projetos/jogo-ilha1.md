# Jogo Roblox: Ilha 1 (mapa, regiões e estruturas)

> Ficha nascida em 2026-12-09 (conversa 011). Continua `jogo-roblox.md`. Arquivos em `C:\sofia\vault\jogo-ilha1\` (mapas SVG, `ilha1-regioes.json` e o gerador em Python).

## Decisões dele [S 2026-12-09]
- A ilha de hoje (quadrado arredondado, ~1000 de diâmetro) será substituída por uma ilha bem maior, a primeira do mundo. Formato escolhido: o 4 (feijão com enseada), variante V5: rio separando campo aberto (oeste) e mata fechada (leste), porto numa baía ao nordeste, templo elevado com cachoeira e lago na nascente do rio, ao sul.
- O mapa serve de planejamento e de base do minimapa. Estilo visual igual ao da interface (couro, latão, pergaminho, fonte Fondamento).
- Ordem pedida: 1) mapas com zoom por região e lista de estruturas; 2) mapa no Roblox sem as peças que precisam de modelo 3D; 3) cada estrutura feita e aprovada uma por vez, por foto; 4) colocar no jogo; 5) minimapa bonito com zoom por região; 6) sistema de mapa; 7) título da região no topo da tela. Antes: minimapa simples no canto superior direito com bússola pequena ao lado.
- Tirar a plataforma voadora e colocar os espantalhos em lugares com sentido no mapa.

## Medidas [O 2026-12-09]
- Ilha: ~1900 x 1500 studs. Escala do mapa: 500 studs = 165 px (1 px = ~3 studs). Mundo: norte do mapa = -Z; centro do mapa = (0,0) de mundo.
- Terreno atual: centro plano, anel de montanhas de r 180 a 380 (picos até 71), praia a 450 a 600. Será refeito, versão 46 do place é o backup.
- Streaming ligado (min 64, alvo 1024). Floresta atual: 73 árvores. Plataforma voadora em y=250 tem a Galeria de animações (30+ rigs R6), os 3 espantalhos (Normal, Defensor, Atacante), Chão e SpawnPlataforma.

## Regiões (8)
1 Porto da Baía; 2 Mata Fechada; 3 Campos Abertos; 4 Pico do Vigia; 5 Vale do Rio; 6 Templo da Cachoeira; 7 Pântano; 8 Costa Oeste e Farol. Estruturas e espantalhos de cada uma, com coordenadas de mundo, estão em `ilha1-regioes.json`. Total: 29 estruturas e 17 espantalhos.

## Riscos e dúvidas abertas [O 2026-12-09]
- Upload: não confirmei o limite para meshes e imagens privadas. A doc fala em 10 por mês sem verificação para distribuir assets e 200 com verificação. Construir com peças nativas e material do motor; mesh própria só onde precisar.
- Minimapa em tempo real com EditableImage exige conta de 13+ com verificação de ID e o botão "Allow Mesh / Image APIs" ligado. Sem isso, imagem estática gerada do terreno real + marcador do jogador.
- Acesso ao templo (escada, ponte ou escalada): ele ainda não decidiu.
- Fotos das estruturas: Studio visível na tela (screen_capture) ou render fora do Studio. Ele ainda não escolheu.
- Terreno: limpar e refazer neste place só com OK dele. Galeria de animações: arquivar em ServerStorage, nunca apagar.
- Escopo grande (29 estruturas): marco jogável logo depois do passo 2.

## Andamento [S/O 2026-12-09]
- Terreno da ilha 1 gerado por código (`ServerStorage.GeradorIlha1`), estrada com praça de pedra, minimapa com marcadores de casas e estrada.
- **V1 confirmada por ele:** Porto, 1.1 Cais e 1.2 Casas do porto (6 casas, quintais, poço, mural, placa de direção, barcos, 8 postes). Bancos removidos a pedido.
- Próximas: 1.3 tendas do mercado (3 tendas 8x8, bordas da praça), 1.4 poste de início (3x3, altura 10, em 471,68), depois região 2.
- Pendente: refazer árvores com `GeradorFloresta.gerar`, minimapa de terreno ainda pixelado (células de 20), Stamina 10x de volta, sem salvar o place sem OK. Erros recorrentes em `sofia/qa-construcao-roblox.md`.
- [S/O 2026-12-09] Região 2: acampamento 2.1 aprovado por ele. Cabana 2.2 em v3 (escala 1.5x, 21x17 virou 31x26, parede 14 a 15). Peças pequenas montadas com primitivas (pratos, canecas, vela, mapa, pão, potes, ervas, lampião, aljava) ele não gostou e foram para `ServerStorage.Arquivo_Ilha0.Cabana_2_2_itens_pequenos`. Cabana v1 e v2 em `Arquivo_Ilha0`.
- **Pendência grande (decisão dele):** props pequenos e identificáveis (louça, potes, ferramentas) pedem modelos de verdade, não bloco e cilindro. Caminhos: (a) Creator Store (`search_asset`/`insert_asset`, revisar scripts), (b) geração de mesh do Studio (`generate_mesh`), (c) modelar no Blender e importar. Todos dependem de ele verificar a conta (ID, 13+) para importar mesh. Fazer depois que ele verificar. Até lá, sem prop pequeno de primitiva.
- Padrão: a v1 de cada estrutura sai em escala grande (personagem tem 5.5 studs, porta 9) e já detalhada. Ver `sofia/licoes.md`.

- [S/O 2026-12-09, noite] Região 2 fechada: cabana 2.2 em (100,250), acampamento 2.1 em (545,505), árvore gigante 2.3 em (303,451) com tronco grosso e raízes baixas andáveis, troncos e pedras 2.4 em ~(99,570), todos aprovados. Distâncias grandes entre as estruturas e todas no meio da mata densa. Minimapa mostra as estruturas por marcas fixas (`ReplicatedStorage.MapaMarcas`, gerado por `ServerStorage.MarcasMapa.gerar()`, rodar via Clone por causa do cache do require).
- **3.1 Fazenda (Campos Abertos), feita, aguardando aprovação final:** casa de fazenda cuidada (centro -472,13,-120), celeiro de madeira vermelha escura envelhecida (-404,13,-114) com palheiro e escada vertical, quintal com cerca, portão, poço e carroça (carroça fora da cerca, perto do portão). Spawn em (-455,14.5,-72). Rodada de 16 correções feita e uma segunda sobre luz e vigas do celeiro. Peças antigas em `ServerStorage.Arquivo_Ilha0.Fazenda_3_1_v1`. Falta ele dizer o que incomodou no guincho do celeiro.
- Próximas: 3.2 trigo (3 canteiros perto de -431,8), 3.3 moinho (-574,-315), 3.4 ruínas (-643,-519), 3.5 acampamento do vigia (-141,-405); depois regiões 4 a 8; poste de início 1.4 por último. Place NÃO salvo, Stamina 10x ainda de teste.
- Ele prefere resposta curta e em palavras simples, dizendo o que a coisa é, não números nem códigos.
- [S 2026-12-10] **3.1 Fazenda aprovada** por ele. Ele confirmou que o place foi salvo. Próximo: 3.2 trigo.
- [S/O 2026-12-10] Trigo: ele sugeriu fazer como a copa das árvores. Plano aceito: 1 touceira de amostra (hastes e espiga, molde próprio por código, prévia sem upload, perto de -431,8), aprovar, depois encher os 3 canteiros com o vento (`VentoFolhas`, tag `FolhaVento`) e medir peso. Upload no grupo só com OK dele.
- [S/O 2026-12-10] Touceira aprovada. 3.2 montado em `Estruturas.CamposAbertos.Trigo_3_2`: 3 canteiros (x -427 a -404; z -8, 16, 40), 288 touceiras de 3 moldes (EditableMesh, só prévia), terra e cerca baixa com passagem. Terreno antigo copiado em `ServerStorage.Arquivo_Ilha0.Terreno_antes_trigo`, amostra arquivada lá também. Não salvar antes de subir os moldes (OK dele). Falta: vento em Play e medir peso.
- [S/O 2026-12-10] Trigo mudou para o leste do celeiro (a posição ao sul ele achou ruim): 2 canteiros espelhados em volta de um caminho (eixo z -68) e 1 menor no fundo; vão aberto na cerca do quintal em x -380 (peças em `Arquivo_Ilha0.Quintal_vao_trigo`). Versão anterior em `Arquivo_Ilha0.Trigo_3_2_posicao1`. Continua prévia, não salvar antes de subir os moldes.
- [S/O 2026-12-10] Trigo, posição 3: ele gostava do corredor comprido, só queria ele encostado ao lado do celeiro (eu li errado e redesenhei). Agora: corredor reto x -375 a -345, z -156 a -84, 3 canteiros, ao lado leste do celeiro; cerca do quintal devolvida. Árvores só existem no Play: posições em `ReplicatedStorage.FlorestaDados` (conferir antes de colocar coisa nova). Versões velhas em `Arquivo_Ilha0`.
- [S/O 2026-12-10] Trigo, posição 4 (desenho aprovado antes de montar): atrás da casa e do celeiro, 2 fileiras de 3 canteiros (576 touceiras), cerca do quintal estendida até z -208, divisória em z -154 com portão no vão casa/celeiro. Vale esta posição; as anteriores estão em `Arquivo_Ilha0`. Falta: veredito, subir moldes (OK dele), medir FPS com o trigo de verdade. Lição: desenhar a planta antes de mexer em posição.
- [S/O 2026-12-10] Trigo, posição 5: não gosta de área cercada vazia, só o caminho do meio. Agora 2 fileiras cheias de x -509 a -384 (972 touceiras). Portão da divisória dá direto no trigo (sem colisão). Risco de pesar: medir FPS assim que subir os moldes.
- [S/O 2026-12-10] Moldes do trigo subidos e aprovados: Models 105374640168442, 106174785972058, 83908776820349 (ids em `ServerStorage.TrigoMoldes_ids`). 972 touceiras já usam eles, então pode salvar. Falta ele ver no Play (vento e FPS; antes, com blocos brancos, marcava 53 a 56) e salvar.
- [O 2026-12-10 17:08] Teste no Play (PC dele, dentro da plantação): 49 FPS com o trigo, 58 sem ele; balança com o vento; console só com o aviso antigo. Proposta: aliviar o trigo antes de seguir.
- Trigo aliviado e com versão de longe (10/12): 732 touceiras; perto <65 tudo, até 160 metade, depois blocos. Perto 51 FPS contra 59,5 sem trigo; para melhorar, molde com menos triângulos (precisa de upload com OK). Resto do jogo: medir antes de mexer. [O 2026-12-10]
- Medição do mapa (10/12): o peso está nas árvores (acampamento 39 FPS, 91 sem elas). Proposta à espera de OK: no LODFloresta, R0_FRENTE 150 -> 90 e R0_LADO 70 -> 50. [O 2026-12-10]
- LODFloresta agora 90/50/40 (antes 150/70/40, cópia "LODFloresta_antes_150" no Arquivo_Ilha0). Ganho 0 a 5 FPS; espera o Samuel decidir se fica. [O 2026-12-10]

- [S 2026-12-10 22:46] Ele zerou o dia 1 (o que está feito). Antes de seguir a história: 3 sistemas (luta, arma, item), com barra e hotcircle. Detalhes e inspirações em `jogo-sistemas.md`.
- [O 2026-12-10 21:49] Colisão das árvores agora sai da própria malha; galpão ganhou apoios. Place não salvo por mim. Em aberto: sombra das copas deixa a mata quase preta; causa da queda de FPS (a floresta não é a principal).
