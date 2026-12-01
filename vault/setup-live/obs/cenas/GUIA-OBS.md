# Cena de jogo, guia para o OBS (v3, 30/11/2026)

Tela base 1920x1080. O jogo ocupa a tela inteira, sem painel de marca. Webcam e chat ficam por cima, nos cantos.

## Cena jogo (`cena-jogo.png`)
Ordem das camadas no OBS, de baixo para cima:
1. Jogo (PC ou celular espelhado): 0, 0, 1920 x 1080
2. Imagem `cena-jogo.png`: 0, 0, 1920 x 1080 (só molduras e a plaquinha do nome)
3. Webcam: 1490, 30, 400 x 225 (por cima da moldura)
4. Chat: 30, 30, 380 x 420 (por cima do painel translúcido)

A plaquinha com o selo e o nome fica logo abaixo da webcam. Se um jogo tiver informação importante num desses cantos, dá para mover webcam e chat no OBS e ajustar a imagem.

## Jogo de celular
Brawl Stars e a maioria dos jogos de celular são na horizontal, então usam esta mesma cena (a tela espelhada do celular entra no lugar do jogo, em 16:9 ou cortada para 16:9). Uma cena vertical só faz sentido para jogo em pé (modo retrato); por enquanto não existe.

## Observações
- Resolução de saída sugerida: 1920x1080 a 60 fps com codificação por processador (x264), por causa do vídeo integrado. Confirmar o bitrate de cada plataforma antes de configurar.
- O chat entra por fonte de navegador do OBS; a fonte exata do chat ainda não foi definida.
- Arquivos antigos (`cena-jogo-pc.*`, `cena-jogo-celular.*`) são o layout anterior com coluna lateral e barra de baixo. Ficam guardados e podem ser apagados quando o Samuel aprovar.

---

# Cena de abertura (`cena-abertura.png`), v1

Tela de "já já começa", 1920x1080. Fundo, selo, título e a placa do relógio já estão desenhados. O número da contagem vem de uma fonte de navegador do OBS.

Camadas no OBS, de baixo para cima:
1. Imagem `cena-abertura.png`: 0, 0, 1920 x 1080
2. Fonte "Navegador" com o arquivo local `contagem.html`: posição 750, 862, tamanho 420 x 130 (dentro da placa)

Contagem (`contagem.html`):
- Por padrão conta 5 minutos. Para outro tempo, a URL do arquivo local leva `?min=10` (10 minutos), por exemplo. Se o OBS não aceitar o parâmetro no caminho do arquivo, edite o `5` na linha `get('min')||'5'`.
- Mínimo de 1 minuto. Ao chegar em zero mostra AGORA.
- A contagem começa quando a cena abre no OBS. Fundo transparente, letra Bebas Neue já embutida no arquivo.

---

# Abertura animada (`abertura-animada.html`), v1

Versão com movimento da cena de abertura. É um arquivo só, com tudo dentro (imagens e fonte). Não precisa do `cena-abertura.png` nem do `contagem.html`; esses dois ficam como versão parada, caso a animada pese.

No OBS: fonte "Navegador", arquivo local `abertura-animada.html`, largura 1920, altura 1080, posição 0, 0. Marcar "Atualizar navegador quando a cena ficar ativa", para a entrada e a contagem recomeçarem toda vez que a cena abrir.

O que se mexe: faixa diagonal entrando e deslizando, selo surgindo, sapo respirando, cabeça balançando com um cochilo de vez em quando, piscada, estrelas piscando, brilho passando na faixa do nome, título entrando letra por letra, estrelinhas subindo ao fundo, contagem que dá um pulso a cada segundo e fica vermelha nos últimos 10.

Opções no endereço do arquivo:
- `?min=10` muda o tempo da contagem (padrão 5, mínimo 1).
- `?leve=1` desliga estrelinhas, brilho e faixas em movimento, para aliviar o vídeo integrado.

Para ver sem o OBS: dar duplo clique no arquivo (abre no navegador).
Limite desta versão: conferi só quadros parados num navegador de teste. A fluidez e o peso no teu PC ainda não foram testados; abrir o OBS e olhar o uso da CPU.

---

# Intervalo animado (`intervalo-animado.html`), v1

Mesma base da abertura animada, com o título "VOLTAMOS JÁ" e a contagem em 10 minutos por padrão (`?min=15` muda). A cada 16 segundos aparece uma mosca, voa em zigue-zague perto do sapo e ele solta a língua e engole. Fonte "Navegador" do OBS, arquivo local, 1920 x 1080, posição 0, 0, com "Atualizar navegador quando a cena ficar ativa". Aceita `?leve=1`. Quando a contagem zera, mostra AGORA.

Com isso, as 3 cenas da etapa 1 existem: abertura (`abertura-animada.html`), jogo (`cena-jogo.png`) e intervalo (`intervalo-animado.html`).


---

# Cena de jogo animada (`jogo-animado.html`), v1

Versão com movimento da cena de jogo, no lugar do `cena-jogo.png` (que fica como versão parada). Fundo transparente. Camadas no OBS, de baixo para cima:
1. Jogo: 0, 0, 1920 x 1080
2. Fonte "Navegador" com `jogo-animado.html`: 0, 0, 1920 x 1080
3. Webcam: 1490, 30, 400 x 225
4. Chat: 30, 30, 380 x 420

O que se mexe: molduras entrando pelas laterais, barrinha vermelha deslizando na base do chat, brilho vermelho que pulsa em volta da webcam, selo da plaquinha balançando e brilho passando no nome. `?leve=1` desliga os brilhos.

Para conferir um instante exato sem esperar (teste): `?seek=12` congela as animações no segundo 12 (vale para `jogo-animado.html` e `intervalo-animado.html`).

Pendente: nada disto foi testado dentro do OBS (o Samuel não pôde testar ainda).


---

# Câmera em tela cheia (`camera-cheia.html`) e moldura do chat (`chat-moldura.html`), v1 (30/11/2026)

Camadas no OBS, de baixo para cima:
1. Webcam em tela cheia: 0, 0, 1920 x 1080
2. Fonte "Navegador" com `camera-cheia.html`: 0, 0, 1920 x 1080 (fundo transparente)
3. Fonte "Navegador" com `chat-moldura.html`: 0, 0, 1920 x 1080 (liga e desliga no olhinho)
4. Chat (fonte Navegador da plataforma): 30, 30, 380 x 420. A fonte exata do chat ainda não foi definida.

O que acontece em `camera-cheia.html`:
- O Sapão sobe do canto de baixo, fica uns 12 segundos, desce e some. Volta depois de cerca de 75 segundos (varia de 50 a 100).
- Em 30% das aparições, no lugar do Sapão vem a cruz da Ordem de Cristo (a mesma do peito dele), entrando girando e crescendo e saindo girando e diminuindo.
- A cada aparição o canto troca: baixo à direita, depois baixo à esquerda.
- Um raio branco com contorno preto corre pela borda a cada uns 7 segundos (varia). Em cerca de 1 vez a cada 8 ele sai vermelho.

Opções no endereço do arquivo: `?visivel=12` (segundos na tela), `?oculto=75` (segundos sumido, em média), `?raio=7` (segundos entre raios, em média), `?cruz=0.3` (chance da cruz), `?inicio=6` (segundos até a primeira aparição), `?leve=1` (sem brilho no raio), `?fundo=1` (fundo marrom de teste, só para ver no navegador), `?forcar=sapao` ou `?forcar=cruz` (só para testar).

Limite desta versão: conferi quadros parados e o laço rodando sem erro num navegador de teste. Fluidez e peso no PC dele ainda não foram testados.


---

# Câmera em tela cheia v2 (`camera-cheia-v2.html`), 30/11/2026

Substitui a v1 (`camera-cheia.html`, que fica guardada). Mesmas camadas no OBS: webcam 1920 x 1080 embaixo, este arquivo por cima como fonte Navegador 1920 x 1080 (fundo transparente), com "Atualizar navegador quando a cena ficar ativa" marcado.

O que faz:
- Raio elétrico no estilo de moldura animada: linha fina e viva em toda a borda, arcos fortes e crepitantes nos 4 cantos, e 4 arcos que correm devagar pelas bordas, com ramificações e faíscas. Tudo se refaz 15 vezes por segundo e nunca some. Cada arco tem um brilho largo e um clarão suave em volta, que ilumina a imagem perto da borda.
- Cor do raio: branco e preto se alternam com fade de 2 segundos (branco por 20 a 40 s, preto por 9 a 18 s). O preto leva um halo branco para aparecer em qualquer fundo.
- Vermelho nunca é a cor do raio e é raro: a cada 14 a 32 s, um só ponto do raio (um canto ou um arco que corre) solta ramificações e faíscas vermelhas, com uma luz vermelha leve em volta, por 3 a 6 s, e depois some devagar.
- Sapão e cruz ficam no meio de baixo e saem de trás da linha do raio, que nunca é cortada. O Sapão sobe com esticada e achatada, balança parado e sai agachando e descendo. A cruz sobe girando e crescendo e sai girando e diminuindo.
- Fica sumido cerca de 75 s e aparece por 12 s; 30% das vezes é a cruz.

Opções no endereço: `?visivel=12`, `?oculto=75`, `?cruz=0.3`, `?inicio=6`, `?fps=15` (menos é mais leve), `?leve=1` (10 fps, sem brilho extra), `?cor=branco` ou `?cor=preto` (fixa a cor), `?vermelho=0.5` (fixa a quantidade de faíscas vermelhas, de 0 a 1), `?forcar=sapao` ou `?forcar=cruz` e `?fundo=1` (só para teste no navegador).

Limite: conferi quadros reais num navegador de teste, sem erros. Peso no PC dele dentro do OBS ainda não foi medido.
