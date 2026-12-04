# Registro da mega atualização do Molde Pé de Sapo (2026-12-02)

## Rodada 0, antes da revisão (eu)
Pesquisa: o fórum do three.js e guias de tecido apontam MeshPhysicalMaterial com sheen, rugosidade alta (0.5 a 1), normal map de trama e mapa de oclusão como base de tecido realista.

Mudanças:
- Forma: o perfil inflado agora é circular, calculado pela distância até a borda (transformada de chanfro e não blur), então as mangas viram tubos mais finos que o corpo. O tronco ganhou curvatura para trás nas laterais e a barra afina embaixo. Grade de 211x237 pontos (antes 161x179).
- Material: MeshPhysicalMaterial com sheen, rugosidade, sheen e brilho por tipo de tecido (cetim brilha, granulado é fosco, ripstop é mais liso).
- Trama em relevo: normal map procedural por tecido (malha em V, furinhos, favo, canelado, ripstop, cetim, granulado), gerado por Sobel e repetido na peça.
- Relevo: bumpMap com costuras afundadas, gola, punho e nome e número em relevo (transfer).
- Oclusão: bordas e cavas mais escuras por cor de vértice, e as dobras fundas também.
- Luz: ambiente de estúdio (RoomEnvironment com PMREM), luz principal quente, preenchimento frio, contraluz, NeutralToneMapping para as cores não lavarem.
- Movimento: vento e respiração no vertex shader, cabide balançando como pêndulo, manequim invisível flutuando; opção "Movimento do tecido".
- Interior: o lado de dentro (visto pela gola) aparece mais escuro.
- 2D no 3D: a sombra pintada entra a 28% e a trama pintada a 30%, porque a luz agora é real.
- Exportar 3D: PNG em 2x com o fundo da cena.
- Ajuste depois do primeiro teste: as cores estavam lavadas por sheen branco; agora o sheen usa a cor do corpo clareada, com intensidade e reflexo do ambiente menores.

## Rodada 1: três agentes de revisão (lógica, realismo 3D, 2D e uso)
Encontrados: 11 bugs de lógica (3 ALTA), 23 problemas de 2D e uso (5 ALTA) e os achados do 3D (abaixo).

Corrigidos de lógica:
- Segurança: tudo que vem do banco agora é validado (cores viram hex válido, números ficam dentro do intervalo, opções só entram se forem da lista). Antes, um modelo com texto malicioso numa cor rodava script para quem abrisse a página.
- Salvamento reescrito com fila por modelo: trocar de modelo, Novo, Duplicar e Excluir durante um salvamento não perdem nem misturam edições, um modelo excluído não volta, e a nova tentativa depois de uma falha grava o modelo certo.
- Edições feitas antes do banco conectar são salvas quando ele conecta (antes sumiam e o status mentia "Salvo").
- Mudança feita por outra pessoa é detectada por um código de revisão e não mais pelo relógio do computador.
- Um modelo com dados quebrados é pulado e não derruba a página.
- Os estilos prontos partem de uma base limpa e mantêm só nome, número, escudo e textos (antes herdavam fonte e cores do estilo anterior).
- Colisão de id no modo simplificado do 3D corrigida, e o PNG 3D avisa quando a aba 3D está fechada.

Corrigidos de 2D e uso:
- Celular: barra que quebra linha, painel com rolagem normal e sem rolagem lateral.
- Número e nome das costas limitados pela largura de cada fonte. O arco não corta mais letras, e o texto de baixo sobe quando não há número.
- Faixa e metades espelhadas nas costas, como numa camisa de verdade.
- Escudo com tamanho máximo, e abaixo da carcela na gola polo. Número da manga recortado dentro da manga. Número do peito vai para o outro lado quando o escudo está no centro. O patrocínio não invade mais o escudo.
- A estampa fica por baixo de punhos, barra e frisos (ribana lisa). Ao escolher uma estampa, a cor vira "tom sobre tom" visível.
- Os controles que não faziam nada agora somem quando não se aplicam. O ângulo gira camuflagem e respingos.
- O monograma PDS não é mais cortado, camuflagem e respingos variam entre frente e costas, e listras e aros não viram mais um bloco sólido.
- Miniaturas sem trama e sem sombra (acabou o moiré).
- O campo Número não mostra letras, o status é lido por leitor de tela, as amostras de cor são maiores no toque e o botão Excluir tem mais contraste.
- Textos: "Listras finas", "Peito (coração)", "Intensidade da sombra", "Tamanho do…", "salvo automaticamente", e a fonte foi para a seção Modelo.

Corrigidos do 3D (rodada 1):
- Fenda entre frente e costas: os vértices da borda agora são puxados até o contorno exato, frente e costas ficam soldadas na costura com a mesma normal, e a textura passou do contorno para o recorte não abrir buraco.
- A gola não atravessa mais o pescoço: os furos foram até o topo. Ganhou também um tubo 3D de ribana na borda do decote (V e redonda).
- Barra e punhos abertos, com o avesso aparecendo.
- O contorno preto pintado saiu do 3D, e a oclusão da borda ficou mais suave (piso 0.84).
- Forma: peito mais cheio, costas mais planas, laterais recuando mais, mangas achatadas e barra levemente aberta.
- Dobras novas: verticais e diagonais saindo da cava (antes as do cetim pareciam acolchoado).
- Sombra projetada real (VSM 2048, macia) no chão, no manequim e na própria camisa. A câmera da vitrine mostra a base.
- Cabide: camisa bem mais chapada, como pendurada de verdade.
- Avesso em tom neutro escurecido, sem a estampa espelhada viva.
- Trama em escala menor e mais sutil (sem chevrons gigantes).
- Manequim com pescoço cônico, tampa e topo arredondado; base sem reflexo branco.
- Movimento: a vitrine não balança mais, e o vento age na barra e nas pontas das mangas.
- Segunda luz de recorte e luz principal mais alta (sombra mais curta).
- Técnico: willReadFrequently nas leituras de canvas e relógio próprio no lugar do THREE.Clock, que está obsoleto.

## Rodada 2: dois agentes de revisão (lógica e 2D, realismo 3D)
Confirmados como corrigidos: os 11 bugs de lógica da rodada 1 (sem erros de JS, modelos antigos v1 migram certo) e a maior parte do 2D. Achados novos: 12 de lógica e 2D (1 ALTA). Corrigidos:
- ALTA: clicar no card do modelo aberto, ou ir A→B→A durante um salvamento, mostrava a versão velha e a próxima edição gravava por cima. Agora o estado que está sendo salvo vale como o atual, e clicar no card aberto não faz nada.
- Mudança de outra pessoa que chega durante o nosso salvamento é respeitada e a tela recarrega.
- Excluir sem rede não perde a edição. Editar durante uma exclusão não trava o status em "Salvando…".
- Modelo novo aparece na lista na hora, mesmo sem banco. O modelo aberto, quando excluído por outra pessoa, sai da tela com aviso e não ressuscita.
- O status não mente mais "Salvo" quando o banco cai, quando não responde ou quando nega permissão.
- O patrocínio desce sozinho para baixo do escudo.
- Limites dos controles iguais aos da validação (escudo até 110, número da manga até 34).
- Doc com subcampo quebrado é consertado, não escondido.
- O campo em foco solta quando chega mudança remota.
- O interior da gola em camisa clara deixou de ficar marrom.
Teste automático do agente rodado de novo depois das correções: passou nos 16 cenários (salvamento, exclusão, remoto, desfazer, modelos antigos, digitação), sem erro de JS.

Corrigidos do 3D (rodada 2: 4 itens corrigidos, 10 parciais, 1 piorou, 3 novos ALTA):
- ALTA: o manequim furava as costas. Agora a camisa é afastada do torso pelo mesmo perfil do manequim (folga de 3 mm), e não há mais como atravessar.
- ALTA: 639 triângulos invertidos na costura viravam dentes de serra. O snap usa só os 4 vizinhos e passo limitado, e triângulos com vértice solto são descartados.
- ALTA: degraus horizontais nas laterais. A distância até a borda agora é exata (transformada de Felzenszwalb no canvas 2x, com semente subpixel) e não mais por chanfro.
- Normal da costura misturada numa faixa de 25% da espessura: sem a linha clara de perfil.
- Corte do tronco elíptico, com peito, cintura e barra diferentes e largura suavizada entre linhas. As mangas caem: 10° na vitrine, 12° no invisível e 28° no cabide.
- Dobras com ruído (sem a corrugação regular), dobras de compressão na cintura da vitrine e de tração do ombro no cabide. Oclusão de cavidade pelo laplaciano escurece o fundo das dobras.
- Estúdio procedural: a caixa com softboxes substituiu o RoomEnvironment. Chão visível com borda que some, sombra de contato na base, poste e base projetando sombra, e parede recebendo sombra no cabide.
- Rugosidade separada: nome, número, patrocínio e escudo com brilho de vinil sobre o tecido fosco. Sheen sem branco.
- A etiqueta "PDS" virou peça 3D dentro da gola (não aparece mais espelhada).
- Pescoço do manequim sem a junta dupla, e torso liso (spline de 48 pontos).
- Sombras só são recalculadas quando algo muda: menos trabalho por quadro.
- Ficou para depois: gola polo em 3D (continua desenhada) e UV por comprimento de arco nas laterais.
Teste automático de lógica rodado de novo: tudo certo.

## Rodada 3: agente de revisão final do 3D, com medição de desempenho
Confirmados: manequim sem furar (medido 0), degraus laterais, chão e sombra, pescoço, etiqueta, sombra só quando precisa, forma do corpo e luz de estúdio. Sem vazamento de memória: 40 edições e 12 trocas de cena com o heap estável entre 21 e 22 MB. 0 erros no console, e o 2D continua funcionando antes e depois do 3D.
Regressões encontradas e corrigidas:
- ALTA: a costura lateral e a do ombro abriram uma fenda fina, por onde aparecia a madeira. Agora frente e costas têm a mesma profundidade na costura (folga medida 0).
- ALTA: a barra do cabide furava a frente nos ombros. A barra foi recuada e afinada.
- MEDIA: a queda da manga invertia triângulos na cava (130/207/784 por cena). O giro agora é pesado pela distância para fora da cava (0 invertidos), e a queda no cabide passou de 28° para 22°.
- Cintura sem "sanfona": dobra quebrada por ruído, só nas laterais.
- Sombra no chão mais macia e mais barata (1024 px, raio 10).
- Ao desligar o movimento a sombra é refeita na pose parada.
- Corrigido um smoothstep com limites invertidos (comportamento indefinido em GLSL).
- Base do manequim sem cara de plástico. Avesso quase neutro, com a estampa não mais legível por dentro.
Pendente (anotado, não feito):
- borda do punho e do ombro ainda levemente serrilhada de perto (o refinamento de snap por Newton ficou para depois);
- estampa um pouco esticada nas laterais (falta UV por comprimento de arco);
- gola polo só desenhada, sem volume 3D.

## Resumo
- 3 rodadas de revisão com 7 agentes no total (3 + 2 + 1, mais a reexecução dos testes automáticos de lógica depois das rodadas 2 e 3).
- Encontrados: rodada 1, 11 de lógica + 23 de 2D e uso + 15 de 3D; rodada 2, 12 de lógica e 2D + 15 de 3D; rodada 3, 9 de 3D (2 regressões ALTA).
- Corrigidos: todos os ALTA e MEDIA, menos os 3 pendentes acima, e a maioria dos BAIXA.

# Segunda leva (02 e 03/12): pesquisa, designer, Coleção e recursos novos
Equipe: 7 agentes (3D, 2 pesquisadores, designer, 2 executores, 1 revisor), e alguns voltaram para a rodada de correção.
- Pesquisa: Europa e clubes grandes (31 camisas, princípios, linha do tempo de estilos, medidas UEFA e FIFA, 16 paletas) e Brasil e submundo (32 camisas, várzea, Venezia, St. Pauli, Bohemians, opções do Pro Clubs e do editor da comunidade, ideias de narrativa para o Pé de Sapo).
- Designer: guia "Como criar camisas nível profissional para o Pé de Sapo" (GUIA_DESIGN.md), especificação de 14 recursos novos e 24 modelos (9 inspirados sem marca nem clube, 15 originais), com contraste do número e do nome conferido em todos.
- 14 recursos novos no editor:
  - padrões: textura tom sobre tom com 7 desenhos (listras, losangos, pele de sapo, vitória-régia, ondas, juncos, mata), V no peito, quartos e faixa central;
  - golas: V cruzado, vovô, padre e cadarço;
  - acabamentos: frisos, selo na barra, faixa do peito em 3 estilos, fitas na manga, raglan, painéis laterais, filetes e desvanecer;
  - costas: estilos de número (cheio, vazado e duplo), placa atrás do nome e frase na nuca.
- Coleção: galeria com filtros por tipo e origem, detalhe com frente, costas e história, e "Usar este modelo", que cria uma cópia sem mexer nos seus modelos (opção de manter seu nome e número).
- Pendentes do 3D resolvidos:
  - gola polo com volume (abas, pé de gola, carcela e botões);
  - UV por comprimento de arco nas laterais (estampa sem esticar);
  - borda refinada por Newton (erro médio de 0.185 para 0.070 px).
- As 7 golas em 3D: transpassada com duas abas, vovô com carcela de 3 botões, padre em pé, cadarço com ilhoses e cordão em X, e friso.
- Rodada de revisão (r5): 0 regressões (22 cenários do teste de salvamento, 41 checagens dos controles novos, XSS em todos os campos novos). Achados: 1 ALTA, 5 MEDIA e 8 BAIXA, todos corrigidos:
  - ALTA: um modelo salvo com "__proto__" poluía o JavaScript de todos os clientes; agora é bloqueado;
  - gola padre e V cruzado sem nó nas pontas;
  - colisões resolvidas: selo com filetes, placa com frase da nuca, arco com nuca, número da frente com escudo, V cruzado com escudo;
  - raglan sem estampa vazando na cunha da manga;
  - aviso de legibilidade agora também para o nome;
  - galeria: Esc volta à grade, nomes repetidos ganham (2), a prévia respeita "manter meu nome" e o DOM caiu de 1,07 MB para 296 KB.
- Os 6 modelos com nota 5 a 6 foram refeitos (o designer dá 8 a 9). Notas finais: 4 modelos com 9, 14 com 8 e 6 com 7.
Pendente (anotado): o tubo da gola afunda um pouco no canto do ombro, a gola padre inclina para trás no manequim, os ilhoses do cadarço ficam 2 unidades fora da fenda, e a frase da nuca some sobre listras da mesma cor (sem aviso).
