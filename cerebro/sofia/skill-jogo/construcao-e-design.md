# Construção, level design, diversão e interface

## Construir
- Grade única para todo o kit (um estudo oficial usou 16 studs) e pivô no mesmo canto em toda peça.
- Kit pequeno de paredes, cantos, portas e telhados, reaproveitado com cor, giro e escala.
- Escolher o estilo de arte antes e medir tudo pelo boneco.
- Sem faces no mesmo plano, peça flutuando ou atravessando (lista completa em `../qa-construcao-roblox.md`).
- Detalhe onde o jogador chega perto. Longe só precisa de silhueta.

## Level design
- Bloco cinza primeiro: mudar um corredor custa arrastar uma caixa. Depois da arte custa caro.
- Cada área tem um motivo: o que o jogador faz ou descobre ali. Área bonita sem motivo vira cenário.
- Marco alto e diferente em cada região para a pessoa se localizar sem mapa.
- Guiar o olhar com caminho, luz, cor e contraste antes de usar seta.
- Alternar aperto e abertura, calma e perigo.
- Distâncias pensadas pela velocidade do boneco: se andar 30 segundos sem nada, encurtar ou pôr algo.
- Gosto do Samuel: simetria natural, nem perfeita nem torta [S].

## Luz e clima
- Definir `Lighting`, Atmosphere e céu juntos e conferir em gráfico baixo e alto.
- Luz local para destacar entrada e objetivo, com poucas sombras.

## Diversão
- Ciclo principal em uma frase: fazer X, ganhar Y, usar Y para fazer X melhor ou ir mais longe.
- Primeiro sucesso nos primeiros minutos, com comemoração clara.
- Pouco texto. Ensinar fazendo, com dica curta no momento do uso.
- A parte divertida não pode ficar atrás de tutorial longo.
- Retorno imediato em toda ação: som, partícula, número, tremida leve.
- Tem que ser divertido sozinho, porque jogo novo começa com servidor vazio.
- Medir depois de publicado: volta no dia 1, 7 e 30, tempo de sessão e em qual passo desistem.

## Interface e celular
- Desenhar primeiro para a tela pequena.
- Posição e tamanho em Scale, com `UIAspectRatioConstraint` e limites de tamanho. Offset só para ajuste fino.
- Nada importante nos cantos de baixo (manche e pulo). `ScreenInsets` na área segura.
- Botão com pelo menos uns 44 pontos de toque.
- Funcionar com toque, mouse e controle. Testar no emulador de aparelhos.
