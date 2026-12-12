# Jogo Roblox: os 3 sistemas e as inspirações

> Ficha nascida em 2026-12-10 (conversa 012). Continua `jogo-ilha1.md`. Os prints ficaram só na conversa; aqui está o que cada um mostra.

## Decidido [S 2026-12-10]
- Antes de seguir a história do dia 1: 3 sistemas (estilo de luta, arma, item). O resto vem depois, aos poucos.
- Barra x círculo: a **barra** é o que vai pra mão; o **hotcircle** substitui o inventário atual (mochila) e serve pra escolher itens e armas.
- Botões de celular: pensar depois.
- Cada coisa pode ser planejada antes; por enquanto é planejamento, ainda não é pra montar.

## Os 3 sistemas, com o primeiro de cada um
1. **Estilo de luta: Combate.** Item na barra nativa do Roblox (tecla 1), reestilizar a barra depois. Só bate com M1 se estiver selecionado (hoje bate em qualquer clique e acerta o ar ou o velho).
2. **Arma: Machado da floresta.** Na barra, com ataques e funções próprios. Guardado, fica pendurado na cintura ou nas costas.
3. **Item: Lampião.** O velho dá no dia 2 (ele ainda explica). Escolhido, vai pra mão; clicando, fica pendurado na cintura.

## Inspirações [S 2026-12-10]
- **99 Noites na Floresta:** barra onde se escolhe o que está na mão (o machado selecionado aparece na mão).
- **Blox Fruits:** estilo de luta na barra; sem selecionar, M1 não bate.
- **GPO:** arma não equipada fica guardada na cintura (espada) ou nas costas (arma grande); lampião na cintura; "hotcircle" (menu em círculo) para o inventário; logo e tela de carregamento ao entrar, com cenário do jogo que troca a cada entrada.
- **Westbound:** hotcircle para itens e armas (abas Tools e Items, segurar Q, vagas com número); lampião vai pra cintura ao clicar; uma tecla chama o cavalo com assobio; ao lado dele outra tecla monta, e Shift alterna a velocidade (não precisa segurar); arma equipada fica na mão; M2 mira e M1 atira; pistolas e arcos têm mira mais simples.

## Depois dos 3 sistemas
Cavalo (chamar e montar), armas de tiro e mira, tela de carregamento com logo, barra com visual nosso. Tudo feito por nós: os jogos são só referência.

## Plano (aprovado 10/12 22:57)
1. Base comum (cada coisa é um item da barra, o servidor sabe o que está na mão e só ele responde) + Combate. Teste: clicar sem apertar 1 não faz nada.
2. Machado: ataques e guardado nas costas (proposta: na cintura deve atravessar a perna e disputa lugar com o lampião; cada arma com o seu lugar).
3. Lampião: reservar o lugar até ele explicar.
- Vagas na barra: 1 combate, 2 machado, 3 lampião (confirmado). Machado guardado nas costas (confirmado). [S 2026-12-10]

## Estado do código [O 2026-12-10]
- Já existe combate (`StarterCharacterScripts.Combate`, `ServerScriptService.Combate` e `EstadoCombate`, bloqueio e espantalhos). Ouve só mouse e controle, então no celular o soco não sai.
- O machado é um modelo soldado no braço pelo `DramaVolta`, só no cliente; o clique nele também dispara o soco.
- Ao morrer a barra do Roblox esvazia e ainda não há salvamento: o servidor precisa devolver o que o jogador ganhou.

## Andamento
- [O 2026-12-10 23:00] Parte 1 feita e testada em Play: `Combate` é um item em `StarterPack`; soco e bloqueio (F) só com ele na mão, no cliente e no servidor. Cuidado: há um LocalScript `Combate` no personagem, procurar o item por classe `Tool`. Cópias em `Arquivo_Ilha0.Combate_antes_da_barra`. Falta: toque no celular testar, botão de bloqueio no celular, ele jogar e salvar. Próximo: machado.
- [O 2026-12-10] Parte 2 feita e testada em Play: machado é item da barra (tecla 2), entregue pelo servidor (`ServerScriptService.Armas`) quando ele pega no toco; guardado fica nas costas; golpe dá 14 e é o único que quebra galho; volta depois de morrer. Golpe com animação provisória (o soco direito). Falta: animação própria dele pro machado, outras funções, salvamento. Cópias em `Arquivo_Ilha0.Machado_antes_da_barra`. Próximo: lampião (ele explica).
- [O 2026-12-10 23:20] Machado ganhou ciclo de 3 golpes feitos por quadros (`ReplicatedStorage.AnimMachado`, Golpe1 a 3): diagonal, de volta, e forte de cima. NÃO publicados: só rodam no Studio (fora dele toca o soco). Falta: veredito dele, publicar com OK e preencher os ids no `MachadoCliente`.
- [O 2026-12-10 23:22] Atalho de teste ligado: `ServerScriptService.AtalhoTeste` (só no Studio) começa o jogo no acampamento, com a chave do baú na bolsa. DESLIGAR (atributo Ligado = false) quando ele terminar de testar.
- [O 2026-12-10 23:26] Machado: ele não gostou do 3º golpe; o ciclo ficou só com Golpe1 e Golpe2. Parte 3 feita: lampião é item da barra (`ServerScriptService.ItemLampiao`), liga com o atributo `TemLampiao` no jogador (o dia 2 deve ligar isso); clique pendura na frente do quadril esquerdo, aceso; guardar sem clicar apaga (regra proposta por mim, falta ele confirmar). Falta ver: posição na cintura ao correr.
- [O 2026-12-10 23:35] Lampião com balanço: `StarterPlayerScripts.LampiaoFisica` (braço pra frente + pêndulo próprio, não é a física do Roblox, pra não arriscar empurrar o boneco). Cintura: tamanho 0,8, bate em tronco e pernas, balança até 55 graus. Cópia anterior em `Arquivo_Ilha0.ItemLampiao_antes_do_balanco`. Falta o veredito dele.
- [O 2026-12-10 23:38] Ele aprovou o balanço. Lampião pendurado sai da barra (fica em `Players.<nome>.Guardado`); a tecla 3 puxa de volta (`Remotes.PegarLampiao`). Decisão da tecla foi minha, falta ele confirmar.
- [S 2026-12-10 23:57] Corrigido por ele: o lampião da cintura só volta pra mão quando for escolhido no hotcircle (a tecla 3 que eu propus saiu). O servidor já aceita o pedido por `Remotes.PegarLampiao`: o hotcircle deve disparar isso. Cópia com a tecla em `Arquivo_Ilha0.LampiaoFisica_com_tecla3`.
- [O 2026-12-11 00:01] Hotcircle primeira versão: `StarterPlayerScripts.Hotcircle`. Tab troca (decisão dele). Vagas 1 a 3 fixas (combate, machado, lampião), 4 a 8 vazias. Ainda não substitui a mochila do botão B. Upload só depois do OK dele.

## Regra de interface [S 2026-12-11]
Toda interface: bem feita, desenhada por fora (arte própria em imagem, não só peças do Roblox), criativa, bonita, limpa e na ideia do jogo. Mostrar a prévia antes de subir.
- Hotcircle: arte "fatia de tronco" gerada em 11/12 00:05 (roda, vaga acesa, 3 ícones), esperando o veredito. Ainda não subiu nem entrou no jogo.
- [S 2026-12-11 00:07] Sobre a primeira arte: bonita, mas ele quer o círculo mais simples e transparente, mão melhor e menos cara de IA. Prévia 2 enviada 00:08 (6 vagas, ícones de uma cor).
- [O 2026-12-11 00:13] Barra nossa: `StarterPlayerScripts.Hotbar` (teclas 1 a 3 e clique). A do Roblox está desligada, a tecla ' está livre (ele vai usar). Símbolos: ids em `ReplicatedStorage.Icones` (vazios, a barra mostra o nome). Arquivos em `C:\sofia\jogo_arte\hotbar\`. Para subir falta ele aprovar a pasta no Studio (Assistant Settings, MCP Permissions). Hotcircle v4 só em prévia.
- [O 2026-12-11 00:20] Pasta que o Studio aceita pra upload: `C:\sofia\jogo-roblox\texturas`. Símbolos no ar: combate 109906486557202, machado 120827564542768, lampião 128804413414336. Modelos 3D (machado 5,4 mil triângulos, lampião 3,5 mil) só em prévia; se aprovar: subir, trocar o Handle do machado e o corpo do lampião sem perder o balanço.
- [O 2026-12-11 00:31] Modelos no jogo: `ReplicatedStorage.Itens.MachadoLimpo` (117283347620009), `MachadoGasto` (130841769836297), `LampiaoModelo` (85912347860975, já usado no item; cópia anterior em `Arquivo_Ilha0.ItemLampiao_antes_da_malha`). Mostruário em `Workspace.MostruarioItens`: depois da escolha, trocar o machado do `Armas` e arquivar o mostruário.
- [S 2026-12-11 00:32] Escolheu o machado B (gasto). Aplicado no `Armas`; mostruário em `Arquivo_Ilha0`. Falta trocar o machado cravado no toco (`DramaVolta`, usa `Itens.MachadoToco`), se ele quiser.
- [O 2026-12-11 00:55] Hotcircle v4 no jogo; corda do lampião ainda feita de peças. Chave (3D e símbolo 2D) e corda 3D prontas em `jogo_arte\modelos\v1\`, esperando OK de upload. Botão da bolsa escondido (`InventarioUI`), a bolsa não abre mais pelo jogador: ver onde a chave vai aparecer.
- [S 2026-12-11 01:02] Chave: só na hotbar por enquanto. Vem aí algo com a tecla ' e uma mochila nova (ele explica depois; não inventar antes). Corda do lampião: volta na mão e volta na cintura, iguais.
- [O 2026-12-11 01:20] Moldes `Itens.CordaMao`, `CordaCintura`, `ChaveModelo`. Chave na barra: `ServerScriptService.Inventario` dá a Tool enquanto houver ChaveBau ou ChaveAntiga (as duas com o mesmo visual). Ao importar GLB o eixo X vem espelhado: conferir antes de posicionar.

## Madrugada de 11/12 (depois das 01:15)
- Trecho do acampamento passou jogando sem o atalho; corrigido o machado repetido ao morrer (`DramaVolta`) e a tecla 1 que não guardava o Combate (`Hotbar`). [O 2026-12-11]
- Câmera: PC igual (Alt); celular trava com item na mão. Interface de celular em `jogo-celular.md`. [S 2026-12-11]
- Publicação: universo 10782461833, place 120245117746024, grupo DGT studio (dono Samuca_jksd), PRIVADO. Link https://www.roblox.com/games/120245117746024 . Ele publica com Alt+P; só ele joga por agora; nome fica "teste". [S 2026-12-11]
- Pendente antes de chamar alguém: conferir Stamina 10x, salvar progresso (não existe), celular em aparelho, câmera entrando na folhagem no acampamento. [O 2026-12-11]

## Cavalo (pedido 2026-12-11, para depois de 14/12) [S 2026-12-11]
- Ordem combinada: 1) modelo 3D parado no Blender (skill `sofia/skill-modelagem-3d`, tubo e torno, realista, 2 a 3 prévias antes de subir); 2) andar, trotar e galopar por quadros; 3) assobio que chama, tecla de montar e Shift para alternar velocidade (Westbound).
- Risco [O]: a skill de modelagem só foi provada em objeto duro; corpo vivo ainda não testado. Montar mexe em câmera e controle do boneco.
- Nada disso foi feito. Limite semanal em 90% em 11/12, volta no domingo à noite.
