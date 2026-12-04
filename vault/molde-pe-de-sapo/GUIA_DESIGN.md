# Como criar camisas nível profissional para o Pé de Sapo

Guia prático para quem desenha no **Molde 2D** (`index3.html`). Ele junta as duas pesquisas (`pesquisa_europa_classicos.md` e `pesquisa_brasil_submundo.md`) com as medidas reais do editor. Os modelos citados estão em `colecao.json`, e as prévias, em `previews/`.

> Resumo em uma linha: **uma ideia por camisa, três cores no máximo, número sempre legível e a história no detalhe.**

---

## 1. Princípios

### 1.1 Uma ideia por camisa
Antes de abrir o editor, escreva a ideia numa frase. Por exemplo: "folha de vitória-régia boiando na água clara" vira creme com uma faixa verde no peito. Cada elemento da camisa precisa servir a essa frase. Se um elemento não conta a história, ele sai.

### 1.2 Os três níveis de leitura
| distância | o que aparece | onde fica no editor |
|---|---|---|
| De longe (TV, arquibancada) | cor do corpo e desenho base | `c.body`, `pattern`, `bandOn` |
| A 2 metros | escudo, gola, punhos, número | `crest`, `collarType`, `cuffOn`, `back` |
| Nas mãos | textura tonal, tecido, frase, selo | `print` em tom sobre tom, `fabric`, `back.sub` (e, com os recursos novos, `tonal`, `badge` e `neck`) |

O nível de marca grande está no 3. O erro de várzea é jogar o nível 3 (detalhe) no nível 1 (estampa gritante).

### 1.3 Proporção de cor 70/20/10
- **70% base:** corpo e mangas (`c.body`, `c.sleeve`).
- **20% secundária:** desenho base, gola, punhos, número (`c.body2`, `c.collar`, `c.cuff`, `c.num`).
- **10% acento:** um fio, o contorno do número, um filete (`c.side`, `c.numLine`, o friso).

Um tom sobre tom (8 a 15% mais escuro ou mais claro que o corpo) **não conta como cor nova**.

**Exemplo** (`brejo-casa`): verde #184722 em ~75%, creme #f9f0dc em ~20% (gola, punhos, número) e ouro #c9a302 só nos filetes laterais.

### 1.4 Contraste com números
- **Regra A:** o número (`c.num`) precisa de **≥ 4,5:1** contra cada cor que passa atrás dele: corpo, listra, faixa e estampa. O ideal é ≥ 7:1.
- **Regra B (com contorno):** se A falhar em alguma cor, use `back.outline` **≥ 4**, com o contorno `c.numLine` a ≥ 4,5:1 contra essa cor e o número a ≥ 3:1 contra o contorno.
- O texto da frente (`c.text`) segue a regra A contra `c.body`.
- A conferência automática está em `tools/build_colecao.py`. Rode `python3 tools/build_colecao.py`.

Contrastes da paleta (WCAG):

| sobre → | verde #184722 | verde-noite #081b0c | preto #111111 | creme #f9f0dc | creme #e3d391 | ouro #c9a302 | verde-rã #2f9e3a |
|---|---|---|---|---|---|---|---|
| creme #f9f0dc | **9,4** | **15,8** | **16,7** | 1,0 | 1,3 | 2,1 ✗ | 3,1 ✗ |
| creme #e3d391 | **7,1** | **11,9** | **12,6** | 1,3 | 1,0 | 1,6 ✗ | 2,3 ✗ |
| ouro #c9a302 | 4,4 ✗* | **7,4** | **7,8** | 2,1 ✗ | 1,6 ✗ | 1,0 | 1,4 ✗ |
| ouro #d6af00 | **5,1** | **8,5** | **9,0** | 1,9 ✗ | 1,4 ✗ | 1,1 | 1,6 ✗ |
| verde #184722 | 1,0 | 1,7 ✗ | 1,8 ✗ | **9,4** | **7,1** | 4,4 ✗* | 3,1 ✗ |
| preto #111111 | 1,8 ✗ | 1,1 ✗ | 1,0 | **16,7** | **12,6** | **7,8** | **5,5** |

\* Ouro #c9a302 sobre verde só passa com contorno, ou trocando pelo **#d6af00** (5,1:1).

**Nunca use ouro sobre creme** em número ou texto: dá 2,1:1.

### 1.5 Tonal é o "premium"
Pela `print` de hoje: escolha um motivo (`ondas`, `losangos`, `riscas`, `sapos`, `pds`, `zigzag`) com `c.print` igual ao corpo escurecido de 10 a 18% e `print.op` em 100.

| corpo | cor tonal sugerida |
|---|---|
| #184722 | #14401d a #143c1d |
| #111111 | #191919 a #1b1b1b |
| #c9a302 | #b18f02 a #b89502 |
| #e3d391 | #d7c681 |
| #2b2e2c | #363a37 |

A diferença tem que ficar entre ~1,1:1 e 1,3:1. Acima disso já é estampa, não tonal.

### 1.6 Storytelling
Os temas do clube são: brejo e lagoa (água, ondas), pele de sapo, vitória-régia, taboa e juncos, a Cantareira (mata), Cumbica e GRU (pista, cabeceiras 09L/27R), Guarulhos 1560, a várzea e o terrão, e o sapo-cururu.

A história mora em: `back.sub` (frase sob o número), texto da frente, a textura tonal e, com os recursos novos, o selo da barra e a frase na nuca. **Abstração sempre:** um sapo desenhado inteiro no peito fica infantil. Use a pele, a pegada, o olho dourado, as ondas.

### 1.7 Off-white no lugar do branco
Use o creme #f9f0dc, não o branco #ffffff. Ele dá ar retrô e caro (é o caminho de várias camisas brasileiras e europeias recentes). Escolha **um** creme por camisa: #f9f0dc e #e3d391 são quase iguais (1,3:1) e não se distinguem na TV.

---

## 2. Unidades do editor (tradução das medidas reais)

A escala é **1 cm ≈ 5 unidades**. O peito vai de x 124 a 376 (252 u ≈ 52 cm, camisa M). O corpo ocupa y 52 a 515.

| medida real | campo | valor recomendado |
|---|---|---|
| Número das costas, 25 a 30 cm | `back.numSize` (altura útil ≈ 0,72 × tamanho) | **170 a 200** (190 ≈ 27 cm) |
| Traço do contorno, 2 a 5 cm | `back.outline` (metade aparece para fora) | 4 a 8 |
| Nome, 5 a 7,5 cm por letra | `back.nameSize` | 36 a 48 (é encaixado em 240 u de largura) |
| Distância nome → número ≥ 4 cm | automático (nome em y 142, número começa em ~178) | não mexer |
| Número da frente, 10 a 15 cm | `frontNum.size` | 50 a 70 |
| Escudo, até ~9 cm de largura | `crest.size` (largura) | **52 a 62** |
| Texto da frente (patrocínio) | `sponsor.size` / `sponsor.y` | 26 a 34 / 290 a 320 (≈ 6 a 10 cm abaixo do escudo) |
| Listras verticais de 4 a 7 cm | `stripes` / `stripeW` | 4 a 6 listras, de 20 a 30 u. Para largura igual: `stripeW ≈ 125/stripes` |
| Pinstripe (fio de 2 a 5 mm a cada 1,5 a 3 cm) | `print.type:'riscas'` | `scale` de 1,6 a 3 (fio de 2,4 a 4,5 u a cada 14 a 27 u) |
| Marinheiro (listra de ~1,5 cm a cada 3 cm) | `print.type:'horizontais'` | `scale` de 0,4 a 0,5 |
| Faixa diagonal (sash) de 10 a 14 cm | `pattern:'faixa'`, `stripeW` (largura = 3×) | 16 a 23 |
| Faixa do peito de 10 a 16 cm, centro a ~22 cm do ombro | `bandY` / `bandH` | y de 205 a 225 / altura de 40 a 60 |
| Xadrez de ~4,5 cm | `print.type:'xadrez'` | `scale` 1 (casas de 22 u) |
| Punho de 2 a 3 cm | `cuffOn` (fixo em ~16 u) | — |

Quando o número tem 2 dígitos, ele é encaixado em 220 u. Com a fonte **Clássica**, um número de 2 dígitos não passa de ~143 (cerca de 21 cm).

---

## 3. Sistema de design do clube

### 3.1 Paletas permitidas
| uso | base (70%) | secundária (20%) | acento (10%) | número |
|---|---|---|---|---|
| **Casa** | verde #184722 | creme #f9f0dc | ouro #c9a302 | creme #f9f0dc + contorno #081b0c |
| **Fora** | creme #f9f0dc | verde #184722 | ouro **#d6af00** (só no contorno e no friso) | verde #184722 |
| **Terceira** | preto #111111, verde-noite #081b0c ou verde-mata #0d3a17 | verde ou creme | ouro | ouro #c9a302 (no preto) ou creme |
| **Goleiro** | ouro #c9a302, verde-rã #2f9e3a ou grafite #2b2e2c* | preto | creme ou verde-rã | preto (no ouro e no verde-rã) ou creme (no grafite) |
| **Treino** | creme-areia #e3d391, verde-noite ou preto | verde | — | verde ou creme |
| **Especial** | livre dentro da paleta | — | ouro como tempero | conferir pela regra A ou B |

\* O **grafite #2b2e2c** é a única cor fora da paleta, e só pode ser usado em goleiro e treino.

**Proibido:**
- Ouro como base de camisa de linha (só o goleiro pode).
- Mais de 3 cores além do tonal.
- Branco puro.
- Verde-rã #2f9e3a como base de linha (é a cor do goleiro).

### 3.2 Tipografia (`font`)
| fonte | k (largura) | caráter | quando usar |
|---|---|---|---|
| `cond`, Condensada | 0,50 | bloco moderno, firme | **padrão** para casa, fora e terceira. É a de melhor leitura nos números |
| `anton`, Pesada | 0,53 | preta e compacta | número grande em treino e especial. Evite contorno grosso (o miolo fecha) |
| `bebas`, Bebas | 0,44 | estreita e alta | nomes longos ("PÉ DE SAPO"). Nos números o traço fica fino: use contorno ≥ 5 |
| `grad`, Clássica | 0,70 | colegial, com serifa | **só retrô** (Xadrez Pipa, Pala 80, Cadarço 92, Terrão). Larga: prefira números de 1 dígito ou `numSize` de 180 aceitando ~143 |

Use uma fonte por coleção da temporada (casa, fora e terceira com a mesma) e reserve a Clássica para a linha retrô.

### 3.3 Escudo
- O escudo é sempre e só o **escudo do sapo**. Nunca use escudo de outro clube, de seleção ou de marca.
- Posição padrão: `crest.pos:'peito'`, no lado do coração (x 330, topo em y 118), com `size` de 52 a 62.
- `centro` (até 110) só em camisa especial sem texto na frente.
- `peito2` só se o número da frente for para o lado do coração.
- Faixas e chevrons passam **atrás ou abaixo** do escudo, nunca cortando o meio dele. Mantenha `bandY ≥ 205` com o escudo no peito.

### 3.4 Texto da frente (patrocínio) e textos
- **Só texto do clube ou fictício:** "GUARULHOS", "VÁRZEA FC", "GRU", "CANTAREIRA". Marcas reais não entram.
- No máximo 1 texto na frente. O texto obedece a paleta: `c.text` = cor do número ou do corpo invertido, e nunca uma cor nova.
- Com escudo no peito, o texto fica em y 290 a 320. O editor empurra o texto para baixo do escudo sozinho.
- `back.sub` (até 18 caracteres) é o lugar da frase: "DESDE 2026", "09L · 27R", "CANTAREIRA".
- O nome das costas tem até 14 caracteres, em caixa alta: "PÉ DE SAPO" (40), "SAPO" (44) ou o apelido.

### 3.5 Coerência da coleção
Casa, fora e terceira compartilham a **fonte**, o **tamanho do escudo**, o **estilo do número** e um detalhe de assinatura (o filete dourado ou a pegada). O tema muda; a família continua.

---

## 4. Checklist de revisão (antes de salvar)

1. [ ] A ideia cabe numa frase, e todo elemento serve a ela?
2. [ ] Contei as cores: base, secundária e acento (o tonal não conta)? São no máximo 3?
3. [ ] Número das costas ≥ 4,5:1 contra **todas** as cores atrás dele, ou com contorno ≥ 4 que passe na regra B?
4. [ ] O número tem `numSize` de 170 a 200 (ou ~143 na Clássica com 2 dígitos)?
5. [ ] O texto da frente tem ≥ 4,5:1 contra o corpo e é texto do clube?
6. [ ] Ouro só aparece como acento e nunca sobre creme em texto?
7. [ ] Escudo do sapo com `size` de 52 a 62, sem faixa cortando o meio dele?
8. [ ] O tonal está sutil? (Afaste o rosto da tela: de longe tem que sumir.)
9. [ ] Gola, punho e número conversam (mesma cor ou mesma família)?
10. [ ] As costas funcionam sozinhas? (Faixa, metades e quartos são espelhados nas costas.)
11. [ ] Vi a miniatura da lista à esquerda? Se não dá para reconhecer a camisa em 54 px, falta conceito.
12. [ ] O goleiro não conflita com o verde, o creme ou o preto da linha?
13. [ ] Nenhum elemento lembra uma marca (três listras, faixa de logos, losangos na manga)?

---

## 5. Erros comuns

- **Número verde sobre listra verde sem contorno.** Corrija com `outline` ≥ 6 em creme ou, nas listras, troque para um número creme com contorno escuro.
- **Ouro #c9a302 em número sobre verde sem contorno** (4,4:1). Use #d6af00 ou contorno #081b0c.
- **Estampa com opacidade alta e cor contrastante** (`camuflagem` ou `respingos` saturados): fica "sublimação de várzea". Use cor tonal e opacidade 100, ou cor contrastante com opacidade ≤ 35.
- **Respingos tonais miúdos em camisa clara** parecem sujeira (testado no goleiro Cururu). Prefira `camuflagem` com `scale` 0,5 a 0,6.
- **Sapinhos (`sapos`) pequenos demais** viram manchas. Use `scale` ≥ 1,4.
- **Faixa do peito cortando o escudo** (`bandY` < 200 com o escudo no peito).
- **Dois cremes na mesma camisa** (#f9f0dc com #e3d391), que parecem erro de tinta.
- **Filetes laterais (`sideLines`) cruzando a faixa do peito.** Desligue os filetes quando houver faixa.
- **Tudo ligado ao mesmo tempo** (filetes, ombros, barra, faixa e estampa). Escolha **um** gesto principal.
- **Nome longo com `nameSize` alto:** o editor encolhe sozinho e o nome fica menor que o número da frente. Prefira "SAPO" ou um apelido curto.
- **Fonte Clássica em número de 2 dígitos** esperando 27 cm. Ela encolhe para ~21 cm.

---

## 6. Receitas (arquétipos → ajustes do editor)

Os valores são só os campos que mudam. O resto fica como em `defaultDesign()`.

**Listra clássica italiana (casa)**: `listrado-classico`
`pattern:'listras', stripes:5, stripeW:25, c.body:#184722, c.body2:#111111, collarType:'polo', c.collar:#f9f0dc, c.cuff:#111111, sideLines:false, num:#f9f0dc, numLine:#111111, outline:6, fabric:'cetim' 30`

**Faixa diagonal andina (fora)**: `faixa-andina-fora`
`pattern:'faixa', stripeW:17, body:#f9f0dc, body2:#184722, collarType:'redonda', collar/cuff:#184722, num:#184722, numLine:#f9f0dc, outline:7, fabric:'granulado'`

**Faixa do peito "folha" (fora)**: `vitoria-regia-fora`
`pattern:'lisa', bandOn:true, bandY:218, bandH:46, body:#f9f0dc, band:#184722, sideLines:false, num:#184722, numLine:#d6af00, outline:6`

**Marinheiro (fora)**: `marinheiro-fora`
`print:{type:'horizontais', scale:0.42, op:100, sleeves:false}, c.print:#184722, body:#f9f0dc, num:#184722, numLine:#f9f0dc, outline:10`

**Mínimo absoluto (estilo 1970)**
`pattern:'lisa', print:'nenhuma', collarType:'redonda', cuffOn:true, sideLines:false`, com a cor da gola e dos punhos igual à do número.

**Jacquard tonal (casa premium)**: `brejo-casa`
`pattern:'lisa', print:{type:'ondas', scale:1.7, op:100}, c.print:#14401d` (corpo −12%), `collarType:'v'` creme e filetes laterais em ouro

**Geometria tonal anos 80 (goleiro)**: `setas-goleiro`
`print:{type:'zigzag', scale:3, op:100}, body:#2b2e2c, print:#363a37`, com gola e punhos em verde-rã

**Quadriculado de pipa (retrô)**: `xadrez-pipa`
`print:{type:'xadrez', scale:1, op:100}, body:#184722, print:#111111, font:'grad', fabric:'granulado', num:#f9f0dc, numLine:#111111`

**Pala de ombro anos 80 (retrô)**: `pala-80`
`yokeOn:true, c.yoke:#184722, body:#f9f0dc, collarType:'v', font:'grad', sponsor:'VÁRZEA FC'`

**Pista à noite (especial)**: `decolagem-gru`
`pattern:'listras', stripes:2, stripeW:4, body2:#e3d391, print:{type:'degrade', op:100}, c.print:#111111, sponsor:'GRU', back.sub:'09L · 27R'`

**Monograma de fundação (especial)**: `olho-de-ouro`
`body:#111111, print:{type:'pds', scale:1.1, op:100, angle:-20}, c.print:#191919`, com gola, punhos e número em ouro, e `back.sub:'DESDE 2026'`

**Monocromo de rua (treino)**: `role-treino`
`body:#111111, print:{type:'horizontais', scale:0.4, op:90, sleeves:false}, c.print:#0d3a17`

**Goleiro "pele de cururu"**: `cururu-goleiro`
`body:#c9a302, print:{type:'camuflagem', scale:0.55, op:70}, print:#b89502, print2:#ad8c02`, com gola, punhos e número em preto

**Com os recursos novos** (ver `RECURSOS_NOVOS.md`):
- **Pele de sapo:** `tonal.type:'pele'` (escuro, 12%), gola `transpassada` e friso de ouro.
- **Faixa genovesa:** `bandStyle:'tripla'` (creme, ouro, creme).
- **Quartos:** `pattern:'quartos'` + `mangas:'cruzadas'` + número `duplo`.
- **Faixa central larga:** `pattern:'central'` com `w:90`.
- **Gola de cadarço com jacquard de losangos:** `collarType:'cadarco'` + `tonal.type:'losangos'`.
- **Vovô com listra e filete:** `collarType:'henley'` + `pin.on`.
- **Ondas do escudo:** `tonal.type:'ondas'`, cor verde a 45% sobre preto.
- **V do salto:** `pattern:'chevron'`, só na frente.

---

## 7. Fluxo recomendado
1. Escreva a frase da ideia e escolha a linha da tabela 3.1.
2. Monte o **nível 1**: corpo e desenho base. Pare e olhe a miniatura.
3. Monte o **nível 2**: gola, punhos, escudo e número. Confira o contraste.
4. Monte o **nível 3**: tonal, tecido e frase. Confira se de longe ainda é limpo.
5. Passe o checklist da seção 4. Exporte frente e costas e compare com o resto da coleção lado a lado.
