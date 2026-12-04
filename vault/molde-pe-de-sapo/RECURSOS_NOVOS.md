# Recursos novos do editor: especificação para implementação

Editor de referência: `pds/template3.html` (caixa 500 × 560, centro em x = 250).
Implementação de referência já testada: `design/tools/novos.js` e `design/tools/patch_proto.py`, que geram `design/prototipo.html`. Os renders em `design/previews/conceito/` saíram desse protótipo. Use o código como **referência de geometria**, não como código final: falta a UI, o 3D e a revisão.

## Regras gerais (valem para todos os recursos)

- **Escala:** 1 cm de camisa M ≈ **5 unidades** (o peito vai de x 124 a 376, ou seja, 252 u ≈ 52 cm).
- **Esquema:** `v` continua **2**. Todo campo novo é opcional. `normalize()` já faz `merge(defaultDesign(), s)`, então basta pôr os padrões em `defaultDesign()` e as regras em `ENUMS`, `NUMS`, `BOOLS` e `STRS`. Um modelo antigo abre igual a antes.
- **Objetos novos** entram na lista de objetos do `sanitize()`: `['c','tonal','trim','badge','neck','quartos','chev','central','pin','sleeveTrim','sidePanel','fade', …]`.
- **Cores novas** entram em `defaultDesign().c`. Isso é obrigatório, porque `sanitize` apaga as chaves de `c` que não conhece. Cada uma também entra em `COLOR_SLOTS`, mas só aparece no painel quando o recurso dela está ligado.

| chave em `c` | padrão | rótulo na UI |
|---|---|---|
| `tonal` | `#0d3a17` | Cor da textura |
| `trim` | `#c9a302` | Frisos |
| `collar2` | `#f9f0dc` | Detalhe da gola (aba, botões, cadarço) |
| `badge` | `#c9a302` | Selo da barra |
| `plate` | `#184722` | Placa do número |
| `numLine2` | `#081b0c` | Segundo contorno do número |
| `pin` | `#c9a302` | Filetes das listras |
| `band2` | `#f9f0dc` | Faixa do peito: 2ª cor |
| `band3` | `#111111` | Faixa do peito: 3ª cor |
| `sleeveTrim` | `#c9a302` | Fita da manga |
| `panel` | `#1e572a` | Painéis laterais |

- **Ordem das camadas em `garment()`** (o novo vai em **negrito**):
  1. sombra no chão
  2. corpo `OUT`
  3. grupo recortado por `bo`, que contém: [**grupo com máscara de desvanecer**: `basePattern` (com **quartos, chevron, central e filetes**) + **faixa por estilo**] + **painéis laterais**
  4. mangas (**cor cruzada nos quartos**)
  5. **raglan**
  6. estampa (`print`)
  7. **textura tonal** (com máscara de desvanecer, se ligada)
  8. ombros (yoke; ignorado com raglan)
  9. punhos
  10. **frisos dos punhos** e **fita da manga**
  11. barra (hem) e **friso da barra**
  12. **selo da barra** (só na frente)
  13. filetes laterais
  14. `contentLayer`: escudo, texto, **número da frente centralizado**, **assinatura da nuca**, **placa**, nome e **número duplo ou vazado**
  15. tecido
  16. luz
  17. costuras (**sem as costuras de cava quando é raglan**)
  18. gola (**tipos novos + friso**)
  19. contorno
- **3D (`texCanvas`, `bumpCanvas`, `holePath`):**
  - Furo de gola: `transpassada` usa o furo do V; `henley` e `mandarim` usam o da redonda; `cadarco` usa o da polo (sem furo).
  - `view3d` recebe `collar.type` mapeado para `v`, `redonda` ou `polo`, na mesma regra.
  - No `bumpCanvas`, friso, fita de manga, selo e placa entram em relevo claro (`#a8a8a8`).
- **Legenda (`patternLabel`):** acrescente quartos, chevron, faixa central e a textura ativa (por exemplo, "lisa + pele de sapo").

---

## Prioridade 1: maior impacto, base do nível profissional

### 1. `tonal`: Textura tom sobre tom (jacquard)
**Por quê:** é o "premium" das camisas modernas: profundidade de perto e cor limpa de longe. Também traz a narrativa do clube (pele de sapo, vitória-régia, ondas, juncos, mata). A `print` de hoje usa uma cor fixa e não tem motivos orgânicos nem um padrão centrado no escudo.

**Estado:** `tonal:{type:'nenhum', mode:'escuro', amt:8, scale:1, area:'corpo'}`
- `type`: `nenhum | listras | losangos | pele | vitoria | ondas | juncos | mata`
- `mode`: `escuro` (preenche com `#000`), `claro` (`#fff`) ou `cor` (`c.tonal`). Com preto ou branco, a textura fica tonal sobre qualquer cor de corpo, inclusive sobre as listras.
- `amt`: de 2 a 100, é a opacidade do grupo em %. Os valores recomendados aparecem na UI: escuro de 6 a 14, claro de 4 a 8, cor de 30 a 70.
- `scale`: de 0,5 a 2,5.
- `area`: `corpo` (clip `bo`) ou `tudo` (clip `ps`, entra nas mangas).

**Desenho** (tudo sai num `<g clip-path opacity=amt/100 fill=cor>`):

| type | geometria (antes da escala) |
|---|---|
| `listras` | `<pattern>` de 24×10 com `rect` de 12×10, em `patternTransform="scale(scale)"`: listras tonais verticais de ~2,4 cm |
| `losangos` | `<pattern>` de 36×36 com o polígono `18,1 35,18 18,35 1,18` (jacquard dos anos 90) |
| `vitoria` | `<pattern>` de 84×74 com duas folhas em "pac-man": círculo r16 em (22,22) com corte em V de 32° apontando para 40°, círculo r11 em (64,58) com corte para 200° e uma gota r2,2 em (64,14). Folha: `M cx cy L (cx+r·cos(a+16°)) (cy+r·sin(a+16°)) A r r 0 1 1 (cx+r·cos(a−16°)) (cy+r·sin(a−16°)) Z` |
| `pele` | sementes `rng(21)` na frente e `rng(22)` nas costas. São `round(150/scale²)` manchas `blob()` de raio (4 a 12)·scale e proporção de 0,8 a 1,3, mais o dobro disso em pintas `circle` de raio (1 a 3)·scale, espalhadas por x de −10 a 510 e y de −10 a 570 |
| `ondas` | anéis concêntricos (`fill:none`, traço de 6·scale) centrados no **centro do escudo** (para `peito`: x 330, y ≈ 118 + altura/2). O raio vai de `largura_escudo·0,62 + i·22·scale` até passar de 560. Nas costas o centro é espelhado (x = 500 − cx), como o eco que atravessa o corpo. Sem escudo, o centro fica em (250,180) |
| `juncos` | `k = round(34/scale)` juncos, com x = 100 + (i+0,5)·300/k ± 4 e topo aleatório entre y 120 e 380. Cada um é um path `M x 530 Q cx meio x' topo` com espessura de (1,6 a 3,2)·scale e ponta redonda. Um a cada três ganha uma "taboa" no topo: elipse de rx 3·scale e ry 10·scale. Sementes 41 e 42 |
| `mata` | `round(90/scale²)` folhas lanceoladas `M0 0 Q9 -11 0 -28 Q-9 -11 0 0Z` com escala de (1 a 1,8)·scale e rotação aleatória. Sementes 31 e 32 |

As sementes são fixas para a camisa sair igual no PNG, no SVG e no 3D.

**UI (seção nova "Textura (jacquard)", abaixo de "Estampa"):**
- "Textura": select com Nenhuma, Listras tonais, Losangos, Pele de sapo, Vitória-régia, Ondas do escudo, Juncos e Mata.
- "Tom": segmentado com Mais escuro, Mais claro e Cor própria.
- Sliders "Intensidade" e "Tamanho".
- Checkbox "Também nas mangas".
- Slot de cor "Cor da textura", que só aparece com Cor própria.

**Aviso:** com `mode≠cor` e `amt>16`, mostrar "Acima de ~15% deixa de ser tonal e vira estampa".

**Modelos:** pele-de-sapo-casa, cadarco-92, taboa-fora, noite-no-brejo, cantareira-terceira.

### 2. `numeros`: Placa, contorno duplo, vazado e número da frente centralizado
**Por quê:** a legibilidade a 50 m é regra (≥ 4,5:1). Hoje, sobre listras, quartos ou faixas, o número só conta com um contorno de uma cor.

**Estado:**
- `back.style`: `'cheio' | 'vazado' | 'duplo'`, padrão `cheio`.
- `back.plate`: `{on:false, nome:false, pad:14 (de 6 a 30), r:6 (de 0 a 20)}`.
- `frontNum.pos`: `'lado' | 'centro'`, padrão `lado`.
- Cores `c.plate` e `c.numLine2`.

**Desenho (costas):**
- **Placa:** um `rect` em `c.plate` desenhado **antes do nome**. A largura é `len(num)·k·1,05·nz + 2·pad`, centrada em x 250. Vai de y `numY − 0,72·nz − pad` até `numY + pad`. Com `nome:true`, a largura passa a ser o máximo entre a do número e a do nome (`len(nome)·k·1,1·ns`) e o topo sobe para `142 − 0,72·ns − pad`.
- **Duplo:** primeiro desenha o número com traço `c.numLine2` de largura `2·outline` (e preenchimento `numLine2`), depois o número normal (traço `numLine` de largura `outline`, preenchimento `num`). Resultado: preenchimento, anel interno e anel externo.
- **Vazado:** `fill:none` e `stroke=c.num` com largura `max(4, outline)`, sem sombra.
- O nome continua com `outline·0,5` em `numLine`.

**Desenho (frente, `pos:'centro'`):** x 250, tamanho `fitSize(num, size, 90, k·1,05)`. A linha de base fica em `spY + fz·0,9` quando há texto da frente, ou em `205 + fz·0,72` quando não há. O contorno é `numLine` de 2,4.

**UI (seção "Costas"):**
- Segmentado "Estilo do número": Cheio, Contorno duplo, Vazado.
- Checkbox "Placa atrás do número", com o sub-checkbox "Placa cobre o nome" e o slider "Margem da placa".
- Slots "Placa do número" e "Segundo contorno".

Em "Texto e número da frente", segmentado "Posição": Lado do peito ou Centro.

**Aviso de contraste:** recalcular `contrast(num, fundo)` para cada cor que passa atrás do número (corpo, `body2`, faixa, placa). Se der < 4,5 e não houver um contorno ≥ 4 com ≥ 4,5:1, mostrar o selo "Número pouco legível" ao lado do slider de contorno.

**Modelos:** guarulhos-1560 (duplo), coluna-especial (duplo + frente centralizada), terrao-retro (placa com nome).

### 3. `golas`: quatro tipos novos
**Estado:** `collarType` passa a aceitar `v | redonda | polo | transpassada | henley | mandarim | cadarco`. Cor `c.collar2` para a aba de baixo, os botões e o cadarço.

As medidas abaixo são da frente e usam a função `band(d,w)` de hoje (mais o friso, ver o recurso 4).

| tipo | frente | costas |
|---|---|---|
| `transpassada` (V cruzado) | interior: `M188 52 L252 144 L312 52 Q250 36 188 52 Z`. Gola de trás: `band('M188 52 Q250 36 312 52',12)`. **Aba de baixo** em `c.collar2`: `band('M312 52 L246 144',14)`. **Aba de cima** em `c.collar`: `band('M188 52 L256 148',14)`, desenhada por último para cruzar a ponta | igual ao V |
| `henley` (gola de vovô) | interior: `M188 52 Q250 100 312 52 Q250 36 188 52 Z`. Bandas de 12 u (na frente e atrás). Carcela: `rect` x 241, y 80, 18×70, rx 2, em `c.collar` com borda `edge` e pesponto no meio. Três botões r 3,6 em `c.collar2` em (250, 98, 117 e 136) | igual à redonda |
| `mandarim` (gola padre) | interior: `M192 54 Q250 96 308 54 Q250 40 192 54 Z`. Pé atrás: `band('M188 52 Q250 34 312 52',16)`. Duas abas que **não se tocam** (abertura de 10 u): `band('M186 50 Q214 80 245 88',16)` e `band('M314 50 Q286 80 255 88',16)` | `band('M188 52 Q250 34 312 52',16)` |
| `cadarco` (lace-up) | colarinho e abas iguais à polo, mas a fenda é em V (`M200 56 L250 134 L300 56 …`) e **sem carcela de botões**. Ilhoses r 1,9 (preto a 55%) nas alturas 96, 108, 120 e 131, com x esquerdo `250 − 12·(134−y)/64` e x direito espelhado. O cordão em `c.collar2` (traço de 2,6) cruza em X entre ilhoses consecutivos, e duas pontas soltas descem ~22 u | igual à polo |

O escudo `centro` com `cadarco` desce para y 192, como já acontece com a polo.

**UI:** o segmentado "Gola" ganha os botões V cruzado, Vovô (botões), Padre e Cadarço. O slot "Detalhe da gola" aparece para transpassada, henley e cadarço.

**Modelos:** pele-de-sapo-casa (transpassada), cadarco-92, taboa-fora e cantareira-terceira (mandarim), terrao-retro (henley).

### 4. `frisos`: friso de contraste (rib tipping) em gola, punhos e barra
**Estado:** `trim:{collar:false, cuffs:false, hem:false, lines:1}`, com `lines` valendo 1 ou 2, e cor `c.trim`.

**Desenho:**
- **Gola:** toda chamada a `band(d,w)` vira `bandT(d,w)`.
  - Com `lines:1`, entra um traço extra `c.trim` de 2,4 no eixo da banda.
  - Com `lines:2`, entram dois traços sobrepostos: `c.trim` com largura `w−3` e, por cima, `c.collar` com largura `w−7`. Isso deixa dois fios de ~2 u nas bordas.
- **Punhos:** o vetor normal do punho esquerdo é `(0,416, −0,909)`. A linha da distância d vai de `(38+0,416d, 214−0,909d)` até `(108+0,416d, 246−0,909d)`, com clip `sl`, e o punho direito é espelhado (`matrix(-1 0 0 1 500 0)`, clip `sr`).
  - `lines:1`: d = 8 e traço de 2,2.
  - `lines:2`: d = 4 e d = 12, traço de 1,8.
  - Só aparece com `cuffOn`.
- **Barra:** `M118 501 Q250 519 382 501`, traço de 2,2, clip `bo`. Só aparece com `hemOn`.

**UI (seção "Gola e escudo"):** checkboxes "Friso na gola", "Friso nos punhos" e "Friso na barra", o segmentado "Fios" (1 ou 2) e o slot "Frisos".

**Modelos:** pele-de-sapo-casa (1 fio, ouro), noite-no-brejo (2 fios, ouro).

### 5. `selo`: selo da barra (jock tag) e assinatura na nuca
**Por quê:** é o nível 3 da hierarquia (o que se vê "nas mãos"). É onde a história mora sem poluir o peito.

**Estado:** `badge:{on:false, text:'' (até 12 caracteres, maiúsculo), pos:'esq'|'dir'}`, `neck:{text:'' (até 24)}` e cor `c.badge`.

**Desenho:**
- **Selo** (só na frente): `<g transform="translate(X 462)">`, onde X = 300 para `esq` (lado esquerdo de quem veste) ou 134 para `dir`. Contém:
  - `rect` de 66×22, rx 4, `fill:none`, traço `c.badge` de 1,4.
  - Pictograma da **pegada de sapo** em (11,15): quatro dedos `M11 15 L5 7 / L9 5 / L13 5 / L17 7`, cada um com uma bolinha r 1,7 na ponta, mais a palma: elipse de rx 3,4 e ry 2,6.
  - Texto em x 42, y 14,6, tamanho `min(9, 40/(len·0,55))` e espaçamento de letras 0,8, na fonte do modelo.
  - Fica acima da barra (y 462 a 484). Com `hemOn`, a barra vai de 493 a 508.
- **Nuca** (só nas costas): texto centrado em (250, 98), tamanho 10, espaçamento de letras 1,5, cor `c.num`, abaixo da etiqueta PDS.

**UI (seção nova "Detalhes de história"):** checkbox "Selo na barra", campo "Texto do selo", segmentado "Lado", campo "Frase na nuca" e slot "Selo".

**Modelos:** pele-de-sapo-casa, noite-no-brejo (nuca), guarulhos-1560, coluna-especial.

---

## Prioridade 2: novos desenhos base e acabamentos de impacto

### 6. `faixaPeito`: estilos da faixa do peito
**Estado:** `bandStyle:'solida'|'filetes'|'tripla'`, com cores `c.band2` e `c.band3`.
- `filetes`: o retângulo de hoje mais dois filetes em `c.band2` de altura `max(2, h·0,08)`, afastados `max(3, h·0,12)` acima e abaixo da faixa.
- `tripla`: três retângulos de altura h/3, de cima para baixo em `band2`, `band` e `band3`.

Os dois vão no mesmo clip `bo` e na mesma posição (`bandY`, `bandH`) de hoje. A faixa total recomendada é de 45 a 75 u (9 a 15 cm), com o centro entre y 230 e 250.

**UI:** segmentado "Estilo da faixa" (Lisa, Com filetes, Três cores) e os slots "Faixa: 2ª cor" e "Faixa: 3ª cor".

**Modelo:** faixa-genovesa.

### 7. `chevron`: V no peito
**Estado:** `pattern:'chevron'` e `chev:{y:230 (120–360), h:30 (10–80), depth:60 (0–140), count:1 (1–3), gap:10 (0–40), dir:'baixo'|'cima', costas:false}`. Usa `c.body2`.

**Desenho:** para k de 0 a count−1, yk = y + k·(h+gap).
- `baixo`: polígono `90,yk 250,yk+depth 410,yk 410,yk+h 250,yk+depth+h 90,yk+h`.
- `cima`: o mesmo polígono com o V invertido (depth aplicado nas pontas).

O desenho tem clip `bo`. Nas costas só aparece com `costas:true` (o padrão é costas limpas para o número).

**UI:** botão "V" em "Desenho base", com os sliders Altura, Espessura, Profundidade, Quantidade e Espaço, o segmentado Aponta para baixo ou para cima e o checkbox "Repetir nas costas".

**Modelo:** perereca-goleiro.

### 8. `quartos`: Quartos
**Estado:** `pattern:'quartos'` e `quartos:{y:270 (200–360), mangas:'iguais'|'cruzadas'}`.

**Desenho:** dois `rect` em `c.body2`: um de x 250 até 500, de y 30 até `y`, e outro de x 0 até 250, de `y` até 550. O corpo de base preenche os outros dois quadrantes. Nas costas, espelhar como `faixa` e `metades` (`/faixa|metades|quartos/`).

Com `mangas:'cruzadas'`:
- Frente: SL (esquerda da tela) = `body2` e SR = `body`.
- Costas: SL = `body` e SR = `body2`.

Assim cada manga fica com a cor oposta ao quadrante de cima ao lado dela, e a mesma manga física mantém a cor nas duas vistas.

**UI:** botão "Quartos", slider "Altura do corte" e checkbox "Mangas cruzadas".

**Recomendação automática:** ao escolher Quartos, sugerir `back.style:'duplo'` ou a placa.

**Modelo:** guarulhos-1560.

### 9. `faixaCentral`: faixa vertical larga central
**Estado:** `pattern:'central'` e `central:{w:88 (40–140)}`. É um `rect` em `c.body2` com x de `250 − w/2`, y 30, largura w e altura 520, clip `bo`, igual na frente e nas costas. O padrão (88 u ≈ 18 cm, cerca de 1/3 do peito) é a proporção clássica.

**UI:** botão "Faixa central" e slider "Largura".

**Modelo:** coluna-especial.

### 10. `fitaManga`: fita da manga (genérica, no máximo 2)
**Estado:** `sleeveTrim:{type:'nenhum'|'faixa'|'dupla'|'ombro', w:8 (4–16)}` e cor `c.sleeveTrim`.
- `faixa`: uma linha paralela ao punho a d = 30 (com a fórmula do normal do recurso 4) e largura w, clip `sl`/`sr`.
- `dupla`: duas linhas a d = 26 e d = 26 + w + 6. **Nunca três.**
- `ombro`: uma fita única em `M198 56 L97 98 L48 210` (e espelhada), traço de largura w com `stroke-linejoin:round`, clip `o`. Corre do colarinho ao punho pela crista do ombro.

**Proibido:** três listras paralelas, losangos em fila, chevrons em série na manga ou qualquer figura que imite uma marca. A UI não deixa passar de 2.

**UI (seção "Gola e escudo", ou uma nova seção "Mangas"):** select "Fita da manga" (Nenhuma, Uma faixa, Duas faixas, Fita do ombro), slider "Largura" e slot "Fita da manga".

**Modelos:** cantareira-terceira (ombro), perereca-goleiro (faixa).

---

## Prioridade 3: construção e efeitos

### 11. `raglan`: manga raglan
**Estado:** `sleeveCut:'normal'|'raglan'`.

**Desenho:** depois das mangas, um path em `c.sleeve` com clip `o`: `M188 52 L92 92 L38 214 L108 246 L124 212 C136 150 170 90 204 57 Q196 52 188 52 Z` e o espelho dele. A costura vai em `M124 212 C136 150 170 90 204 57` (e espelhada), com traço preto a 28% de 1,3. Em `seamsLayer`, retirar as três costuras de cava e ombro (`M124 212 C134 168…`, `M129 214…`, `M191 59 L95 99` e os espelhos). Com raglan, `yokeOn` é ignorado.

**UI:** segmentado "Manga": Normal ou Raglan.

**Modelo:** aquecimento-treino.

### 12. `painelLateral`: painéis laterais
**Estado:** `sidePanel:{on:false, w:24 (10–40)}` e cor `c.panel`.

**Desenho** (no grupo `bo`, depois da faixa):

`M120 210 L(124+0,6w) 214 C(128+w) 300 (122+w) 400 (118+w) 520 L110 520 C122 400 128 300 120 210 Z`

mais o espelho. O painel segue a costura lateral e afina na axila. Se os filetes laterais (`sideLines`) estiverem ligados, a UI sugere desligá-los.

**UI:** checkbox "Painéis laterais", slider "Largura" e slot "Painéis laterais".

**Modelo:** aquecimento-treino.

### 13. `filetes`: listra com filete (grossa + fina)
**Estado:** `pin:{on:false, w:3 (1–8), off:6 (2–20)}` e cor `c.pin`.

**Desenho:** em `basePattern`, para cada listra vertical de centro cx e largura w, acrescentar dois `rect` de largura `pin.w` em `cx − w/2 − off − pin.w` e em `cx + w/2 + off`. Para `aros`, fazer o mesmo na vertical. Os filetes ficam dentro da máscara de desvanecer.

**UI:** checkbox "Filete ao lado das listras", sliders "Espessura" e "Distância" e slot "Filetes".

**Modelo:** terrao-retro.

### 14. `desvanecer`: desenho que some (fade)
**Estado:** `fade:{on:false, dir:'sobe'|'desce', start:100, end:50}`. Os valores vão de 0 a 100, em % da altura do corpo (y 52 até 515).

**Desenho:** `<mask>` com `linearGradient` em `userSpaceOnUse`, de y(end) até y(start), com y(p) = 52 + 463·p/100. Em `sobe`, a opacidade vai de 0 em `end` a 1 em `start` (forte na barra, some para cima); `desce` faz o contrário. A máscara se aplica ao **desenho base + faixa + filetes** e, separadamente, à **textura tonal**. Ela não afeta a cor do corpo, as mangas, a estampa nem os textos.

**UI:** checkbox "Desvanecer o desenho", segmentado "Some para cima" ou "Some para baixo" e os sliders "Começa em" e "Some em".

**Modelo:** taboa-fora (juncos fortes na barra que somem em 62%, abaixo do número).

---

## Fora do escopo (de propósito)
- Elementos de marca: três listras, swoosh, casal sentado, losango duplo, chevrons de ombro em série e logos de fabricante. O "elemento repetível" do Pé de Sapo é a **pegada do selo** e a **fita única do ombro**.
- Patrocínio na manga ou nas costas: fica para uma próxima rodada (no amador, o limite é 1 máster, 1 na manga e 1 nas costas).
- Ângulo da faixa diagonal (hoje ~63°; o clássico é 35 a 45°). Se der tempo, entra como `sashAngle` de 35 a 70.

## Ordem sugerida de entrega
1. tonal
2. numeros
3. golas
4. frisos
5. selo
6. faixaPeito
7. chevron
8. quartos
9. faixaCentral
10. fitaManga
11. raglan
12. painelLateral
13. filetes
14. desvanecer

Com os recursos 1 a 5 prontos, 16 dos 24 modelos da coleção funcionam por inteiro.
