# Jogo no Roblox (mini projeto)

> Ficha nascida em 2026-12-08 (conversa 010). Ideia do jogo ainda não contada. Não tem a ver com o Kit++, pelo menos por enquanto [S 2026-12-08].

## Regras dele para este projeto [S 2026-12-08]
- Eu (Sofia) comando e controlo o máximo possível; ele decide.
- Nada salvo na conta do Enzo (sem conector, skill ou projeto na conta). Configuração só local, no PC.
- Nada pago.
- ZERO coisa pronta: nada da Toolbox ou da Creator Store, nem modelo, nem animação, nem nada copiado. Tudo feito por nós (código, Blender, geradores) [S 2026-12-08]. Sites CC0 (Poly Haven, Kenney etc.) também ficam fora.
- Exceções liberadas por ele: animações dele (grupo DGT studio), itens bacon de teste, materiais e fontes do próprio motor, e "só dessa vez" os sons de impacto Pro Sound Effects da biblioteca licenciada do Roblox (9117967965, 9117968168, 9117968670) [S 2026-12-08].
- Upload no grupo DGT studio (33372068) só com OK dele, e mostrando a prévia antes. Publicar nunca.

## O que ele quer sentir no jogo [S 2026-12-08]
- Jogos de referência: GPO (jogabilidade, movimentação, qualidade), 99 Noites na Floresta e Westbound (natureza, animais, funções).
- O que pesa para ele: animações de movimento e de luta, qualidade do mapa, do boneco e das texturas, sensação de peso, e os "tecidos" (cabelo, pelo, folhas, natureza, couro).
- Ideia de jogo: ainda nenhuma pronta; visão abaixo.

## Entrevista, rodadas 1 e 2 [S 2026-12-08]
- Câmera atrás do ombro.
- Combate: corpo a corpo, armas de fogo e momentos de pouco combate (sobreviver e explorar).
- Visual: mistura de semirrealista (proporções tipo GPO com materiais caprichados) e low-poly bonito.
- Jogadores: mundo aberto, você guia sua aventura; natureza em abundância; cidades e vilas fixas; NPCs; pode criar grupo e jogar com amigos ou sozinho; PvP no futuro.
- Mundo: antigo, pouco urbano, com alguma tecnologia; steampunk sem exagero e sem virar o foco. Ilhas e mar legais; oceano e céu interativos ficam para o futuro.
- Progressão: nível e atributos, equipamento, acampamento e dinheiro e fama (os quatro).
- Animais: caça, montaria, perigo e vida do cenário (os quatro).
- Morte: volta sem perder nada, renasce na última vila.

## Pesquisa de ferramentas (2026-12-08) [O]
Tudo gratuito, salvo onde marcado. Fonte principal: documentação do Roblox (create.roblox.com) e repositórios no GitHub.
- **Roblox Studio MCP (oficial, embutido no Studio).** Ligar em Assistant > ... > Manage MCP Servers > Enable Studio as MCP server; "Quick connect" liga o Claude Desktop e o Claude Code. Config manual no Windows: comando `cmd.exe`, args `/c %LOCALAPPDATA%\Roblox\mcp.bat`. Ferramentas: ler/editar/buscar scripts, rodar Luau, gerar malha 3D, material, animação R15 (até 10 s), avatar R15, modelo com peças, buscar e inserir itens da Creator Store, subir imagem, ver a árvore do jogo, iniciar/parar teste, ler o console, print e vídeo da tela, simular teclado, mouse e andar com o personagem, salvar o place (nunca publica). Aviso do Roblox: o cliente lê e altera o place aberto.
- O config fica no PC (`claude_desktop_config.json`), não na conta. Mas o uso gasta o limite da conta do Enzo. Funciona pela ponte do PC: as ferramentas aparecem para mim como `Roblox_Studio__*` [O 2026-12-08].
- **Roblox Assistant** (IA do próprio Studio): grátis, com limite de uso que os devs reclamam que acaba rápido. Usar Assistant com Claude Code exige chave de API paga, então não.
- **Geradores do Studio:** Texture Generator (textura que entende a malha), Material Generator (material repetido com mapas PBR, 512x512), Cube 3D (malha por texto; API sem custo segundo o fórum oficial).
- **Código fora do Studio:** Script Sync do próprio Studio ou Rojo (VS Code + plugin). Só se o projeto crescer.
- **Blender + MCP** (`ahujasid/blender-mcp`, gratuito e aberto): Claude mexe no Blender (modelar, cena, rodar Python). Precisa do `uv` e do addon. Bom para ajustar e exportar; personagem complexo do zero sai fraco.
- **Animação:** gerador do MCP (até 10 s); Mixamo (grátis, conta Adobe) com o addon "Blender rig exporter/animation importer" para R15, trabalhoso; Animation Editor do Studio.
- **Itens prontos CC0 (uso livre, sem crédito):** Poly Haven, ambientCG (texturas PBR e HDRI), Kenney, Quaternius (modelos low-poly, UI, sons). Freesound tem licença por som: conferir cada um.
- **Áudio no Roblox:** mais de 100 mil sons e músicas grátis na Creator Store. Subir áudio próprio é grátis, com limite de 100 por 30 dias sem verificação de identidade (2.000 com verificação).
- **Não achei / não testei:** gerador de música original grátis e bom; o preço e o limite real do Cube e do Assistant hoje.

## Configuração (feita em 2026-12-08) [O]
- Studio: Assistant > Manage MCP Servers > Enable Studio as MCP server ligado.
- O app do Claude é a versão da Microsoft Store. O config fica em `%LOCALAPPDATA%\Claude-Data\claude_pzs8sxrjxfjjc\claude_desktop_config.json`, achado pelo modo desenvolvedor (Ajuda > Solução de problemas). Tem cópia de segurança na mesma pasta. Entrada `mcpServers.Roblox_Studio` = `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`.
- Testado às 18:46: listei o Workspace do place "teste" (placeId 120245117746024: Baseplate, SpawnLocation, Terrain) e tirei print da tela.
- Ferramentas extras que vieram além da doc: generate_scene, generate_texture, segment_mesh, auto_setup_avatar, video_capture, skills do Roblox (list_roblox_skills).
- Regra minha: antes de mexer no place, confirmo com ele; salvar só quando ele pedir; publicar nunca.
- Falta, só se precisar: Blender (já instalado) com blender-mcp e `uv`.

## Peça 1: campo de teste (começou 2026-12-08, no place "teste") [O]
- Linha de chegada: clareira com grama e árvores no vento e luz caprichada; boneco com corrida, dash e combo de 3 golpes com peso (pausa no impacto, câmera tremendo, recuo, som); boneco-alvo. Pronto quando ele jogar 5 min e der o veredito.
- Documentação: `Workspace.GlobalWind` mexe grama do terreno, nuvens dinâmicas e partículas. Árvore e cabelo não balançam sozinhos; no índice da doc não achei física de cabelo ou tecido. Árvore balançando = script meu; cabelo e couro = truque com ossos, a estudar.
- `Lighting.Technology` não pode ser lido nem mudado pelo MCP (falta permissão): ele muda à mão para Future.
- Feito: terreno de grama 300x300 com manchas de lama e folhas, morrinhos e uma trilha; 73 árvores, pedras e arbustos na pasta `Workspace.Clareira`; vento (6,0,3); luz de fim de tarde, atmosfera, correção de cor e nuvens. Spawn subiu para y=2,6. Baseplate ficou embaixo, sem mexer.
- Print da tela veio preto: o Studio precisa estar visível na tela.
- 19:1x: ele liberou o gerador de IA do Roblox ("tenta usar, se não ficar bom vê aí"). O `generate_mesh` falhou 4 vezes com "Failed to fetch image for model generation" (problema do lado do Roblox). Plano B: árvore v2 por código, módulo `ReplicatedStorage.GeradorArvore` (tronco curvo em 6 partes, 4 a 6 galhos, folhagem em cartas de folha + miolo). 3 amostras em `Workspace.AmostrasV2` (420 partes, cerca de 140 por árvore). Cor da lama, terra e folhas no chão ajustada com SetMaterialColor.

## Peça 2: combate e espantalhos (2026-12-08 noite) [O]
- **Espantalho v7** (malha por código, modelo 139220413614949): base, mastro, boneco e braços separados. Três templates em `ReplicatedStorage`: EspantalhoNormal (em T), EspantalhoDefensor (azul: panela, ombreiras, peitoral, escudo de braçadeira no antebraço esquerdo) e EspantalhoAtacante (vermelho: bandana, faixas, cara brava). Palha e madeira iguais nos três. Cores e normal maps (imagem): normal 99880588496193 / 95139057158757, azul 134710022003244 / 81663439928808, vermelho 122526692455271 / 132139495205560.
- **Rig:** Defensor e Atacante têm Torso invisível, Motor6D "Right/Left Shoulder" com a junta no canto do ombro (igual R6) e AnimationController. Tocam as animações R6 dele direto, pelo servidor.
- **Sistemas:** `EstadoCombate` (escudo 15, quebra 4 s, regen 3/s, combate 6 s), `IAEspantalho` (defensor: guarda 8 golpes, abre 4 s; atacante: alcance 6, combo 1..5 com os tempos do player, knockback, pausa 4 s), `Combate` servidor e cliente, `Bloqueio` (F/L2, anda a 7, sem atacar nem dash), `GolpeRecebido`, `ReacaoEspantalho` (balanço, som, número, palha 83037795632466), `HUD` (atlas v3 139372994778396: vida, anel de stamina e escudinho com fade em combate), `Stamina`, `Health`.
- Backups em `ServerStorage` (scripts antigos desligados, espantalhos v4 a v6, malhas). Nada apagado.
- Otimização (2026-12-09): os 2,7 GB eram do Studio, não do jogo. VentoFolhas v3 (~0,9 ms/quadro), galhos sem física, árvores Atomic + StreamingMesh, GeradorArvore v5 com `M.otimizar`. Limpeza: versão 43 = antes, versão 44 = depois (34 itens apagados). Sem a Baseplate, quem sair do terreno cai no vazio.
- Ilha (2026-12-09): areia em volta + mar até ~960 (fundo -55, água no nível 1). Sem nado (SemNadar). Afogamento no servidor: 15 s de ar, 10 dano/s, bolha na HUD no lugar do escudo. Stamina 10x pra teste (MAX 1000, regen 280): regular depois. Versão 44 = antes, 46 = depois.
- Aberto: poeira do dash só local; PedrasArbustos.

## Lições do projeto [O 2026-12-08]
- `require` pelo execute_luau cria outra instância do módulo, separada da dos scripts: conferir pelo estado (atributos, GUI), não pelo módulo.
- Exportação glTF do trimesh vira o V: imagem invertida na vertical e canal G do normal map invertido. Import GLB gira 180° em Y.
- Som sintetizado não convenceu: pra som, testar trecho curto e, se não passar em 2 tentativas, propor biblioteca.
- Junta de braço tem que ficar no canto do ombro (como no R6), senão o braço solto entra no corpo.
- Antes de qualquer trabalho no jogo, abrir `sofia/skill-jogo/SKILL.md` (guias de otimização, construção e programação). [O 2026-12-10]

## O que fazer no jogo: ideias dele [S 2026-12-10]
- Base própria tipo 99 Nights in the Forest; exploração e inventário tipo Quarantine-Z; montaria e armas tipo Westbound; nado e navios tipo Rell Seas, Vox Seas e GPO; história com NPCs, ambientação e animais tipo Zelda e The Forest.
- Minha proposta (não aprovada) [O]: primeiro um ciclo só (sair da vila, explorar, juntar, voltar e melhorar o acampamento em ponto fixo); depois cavalo e arma; depois história; navios por último, com a segunda ilha.
- **Decidido [S 2026-12-10]:** o centro é viajar atrás de história e descoberta. Nada da visão dele sai; ele não quer corte. Ele conta comigo para não deixar abandonar.
- Ordem proposta, cada etapa jogável [O]: 1) sair da vila, ouvir uma pista, achar um lugar escondido, inventário pequeno (5 min); 2) cavalo; 3) animais e armas; 4) acampamento e base; 5) navio e segunda ilha. Cada etapa: ele joga e o Felipe pode testar.

## Etapa 1: primeira descoberta (montada 2026-12-10) [O]
- Spawn agora no porto (430,-135), virado para a árvore gigante; posição antiga no atributo `PosAnterior` do SpawnLocation (fazenda).
- `workspace.Bau_Arvore`, `ReplicatedStorage.Itens`, `Remotes.Inventario`, `ServerScriptService.Inventario`, `StarterPlayerScripts.InventarioUI`. Itens só valem na sessão (não salvam ainda).
- Caminho porto ao baú: 569 studs. O jogo desliga o nado de propósito (`SemNadar`): religar quando chegar o mar.
- Baú e bolsa v2 [O 2026-12-10]: modelos 101804991002549 (corpo) e 99757086385693 (tampa), atlas 74167389708133, som 74585393160980, faísca 88103116844317 (grupo). Cena em `InventarioUI`; v1 no `ServerStorage.Arquivo_Ilha0`. Modelo GLB entra virado 180° no Y.

## História, dia 1 (ideia do Samuel) [S 2026-12-10]
1. Chega na ilha (menu e cena no futuro) e conhece o velho, dono do galpão, que oferece dormir lá.
2. Galpão trancado. Chaves num baú na casa do velho, também trancado.
3. O neto brincou com a chave do baú, perdeu na floresta e aponta a direção. Chave no chão, segurar T.
4. Anoitece, barulho no caminho de volta, ele vai por outro lado e chega no acampamento; tira o machado do tronco e usa contra o que estiver na frente.
5. Velho abre o baú (some em fade) e o galpão; o cavalo pula nele; cama no 2º andar; fim do dia 1.
- Dia 2 (resumo dele): buscar feno na fazenda.
- Diálogo [O 2026-12-10]: `workspace.NPCs.Velho` (dummy R6 provisório), `ReplicatedStorage.Dialogos`, `DialogoUI`, `ServerScriptService.Historia` (atributo `Etapa`). Voz: ruído soprado soa como explosão; usar só voz contínua (`vault\jogo-ilha1\velho\gerar_fala_v3.py`).
- Voz do velho [O 2026-12-10]: "hmm" da biblioteca de áudio do Roblox (ids em `Dialogos.voz`), sem upload. Exceção ao "nada pronto", pedida por ele nesta voz [S 2026-12-10].

## NPCs com vida (mais pra frente) [S 2026-12-10]
- Todo NPC sempre fazendo algo, livre no mapa mas preso a uma rotina, variando de leve.
- Quem terminou a quest 100% vê o velho na casa dele ou na varanda.
- Falta salvar o progresso entre sessões (hoje `Etapa` zera ao sair) [O].
- Caminhada atual [O]: `StarterPlayerScripts.VelhoAnda`, pontos fixos até a porta, só na tela de cada jogador.

## Velho: como está (2026-12-10) [O]
- Vestido no jogo: barba 89173637370183, chapéu 103372315148364, bengala 95067169137938, camisa 79230960754717, calça 138426368129017, rosto 75695124576833. Cópia sem roupa em `Arquivo_Ilha0.Velho_sem_roupa`.
- `VelhoAnda`: caminho contorna os varais da carroça; ele para a 16, traz o jogador a 28 (só com `Etapa` 1), chama com "hmm" e balão.
- Casa do velho: `Casa_1_2_pequenaA` (385,..,-120), a da cerca em frente ao galpão.
- Não há `PlayerModule` nos PlayerScripts dele: nunca esperar por ele (travou o script no teste).

## Casa do velho (2026-12-10) [O]
- `Casa_1_2_pequenaA.CasaVelho_Interior`: porta aberta, camas dele e do neto, mesa, lareira. Originais (casa fechada, baú na floresta) em `Arquivo_Ilha0`.
- Baú em (375.4,8.35,-120), atributo `Base`; trancado até o jogador ter `TemChaveBau`.
- Neto [O]: `workspace.NPCs.Neto` (R6 em 0.68, pirata: camisa, calça, rosto, cabelo, chapéu, tapa-olho, espada), `NetoBrinca`, nós `n_*`; `Etapa` 3 = sabe onde está a chave (árvore gigante).
- Chave do baú [O]: `ChaveFloresta`, remoto `PegarChave`, `Etapa` 4 = tem a chave. Etapa 5 = velho leva até em casa; 6 = baú aberto e sumido, chave do galpão. Drama da volta pronto (`DramaVolta`, `Etapa` 4, `Acampamento_2_1`; velho de lampião na saída da mata). Próximo: cavalo, cama.
- Galpão [O]: `Galpao_Interior` e `PortaGalpao` (abre com `Etapa`>=6, segurar T); originais em `Arquivo_Ilha0`. Árvores nossas desde 10/12: `ArvoresMoldes` (7 espécies x 5), `LODFloresta` sorteia por posição; arvorezona = `Malha` + `Colisao`; folhas e casca com textura nossa; regiões em `FlorestaEspecies`. Falta: cavalo, fim do dia, salvar.
