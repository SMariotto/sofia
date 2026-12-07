# SofiaBrush (teste 2: pincel na mão)

Teste de viabilidade do jogo. `index.html` é o teste atual (pincel na mão, sem pinça); `teste-pinca.html` é o teste anterior (pintar com a pinça), guardado para comparação.

Como abrir:
1. Dê dois cliques em `iniciar.bat` (sobe um servidor local e abre http://localhost:8000). Precisa de internet para baixar o modelo de mão na primeira vez. O teste antigo abre em http://localhost:8000/teste-pinca.html.
2. Clique em "Iniciar câmera", permita a câmera, escolha a câmera na lista. Deixe 640x480 e modelo CPU.
3. Aponte o indicador: o pincel aparece na sua mão. Fique parado uns 2 segundos com a mão onde quer que seja a "tela": o jogo calibra sozinho (Espaço calibra de novo).
4. Empurre a mão para a frente (em direção à tela) para encostar o pincel. Quanto mais empurra, mais pressão. O medidor à direita mostra a profundidade; a marca vermelha é onde o pincel encosta.
5. Encoste a ponta num pote de tinta (esquerda) para pegar a cor. Mergulhar em outro pote mistura as duas cores. A gota cinza ("água") limpa o pincel. A tinta acaba com o uso: mergulhe de novo.
6. Escolha o pincel no suporte (direita): redondo, chato, spray ou fino.
7. Teclas: Espaço calibra, C limpa, Z desfaz, V esconde a câmera, S salva PNG.
8. Pinte uns 2 minutos e clique em "Relatório"; cole o texto na conversa.

Para fechar, feche a janela preta do `iniciar.bat`.
