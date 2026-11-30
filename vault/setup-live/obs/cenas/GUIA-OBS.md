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
