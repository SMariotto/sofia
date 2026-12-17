# CAMISAS NOCORRE (revenda aos amigos)

> Tipo: projetos | Criado: 2026-12-16 | Teto: 15 KB

## Objetivo [S 2026-12-15]
Comprar camisas "tailandesas" de times na NoCorre (nocorrepro.com.br), com preço de atacado a partir de 6 peças (regra dita por ele), ficar com 2 ou 3 e vender o resto aos amigos cobrando um pouco mais. Não precisa chegar no Natal. Ele só compra depois de os amigos confirmarem e pagarem Pix. O dinheiro das peças dele vem das avós.

## Regras dele [S 2026-12-15]
- Nada vai aos amigos nem à NoCorre, e nada se compra, sem OK dele.
- Os amigos sabem que é tailandesa (réplica). Nunca citar a Sofia em texto para eles: para os amigos é "uma automação".
- Conversa toda por WhatsApp.

## NoCorre [O 2026-12-16]
- Fornecedora de atacado a partir de 6 peças; Pix ou cartão até 12x (InfinitePay); processa em até 48 h; frete por CEP na sacola; troca em 7 dias (personalizadas sem troca). Para o CEP 07080-020 o site mostra "receba até sexta, 18/dez": prazo curto demais, não confirmado.
- Alertas meus: sem CNPJ nem razão social na página, sem avaliações nem Reclame Aqui que eu tenha achado, produtos "tailandesa" sem selo oficial, versão 0.1.0 no rodapé. Revenda de réplica com escudo pode ser crime de marca (art. 190, Lei 9.279/96, pelo que sei, sem confirmar com advogado). Ele decidiu seguir [S].
- WhatsApp comercial da loja: +55 11 99174-2653. Ele mesmo enviou 5 perguntas em 16/12, 00:30: Retrô, Premium e Tailandesa contam juntas nas 6 peças? Nota fiscal e CNPJ? Frete e prazo para 07080-020? Um Pix e um envio só? Vendem jaquetas de time? Sem resposta até agora.

## Os amigos [S 2026-12-14 e 15, conversas do WhatsApp]
- Felipe: 10 modelos de R$ 75 a 160; achou caro nas retrô; precisa da mãe e não sabe se deixa. Matheus: cerca de 2 peças, dinheiro de Natal só na semana que vem; 4 modelos de R$ 70 a 140. Miguel: cerca de 2 retrô, decide pelo preço, sem dinheiro agora; perguntou se a loja é confiável e ele disse que sim. Nenhum confirmou, ninguém pagou Pix.
- Os amigos acham que os preços ditos são do fornecedor, sem margem. Ele disse ao Felipe "se a gente levar junto, cada um umas duas pelo menos, já fica esse preço, talvez menos" antes de saber a regra do desconto. Meu alerta: dizer a margem abertamente e conferir o desconto antes de fechar com eles.
- Samuel: 3 peças dele (Vasco, talvez Barça, uma a definir), ainda sem foto nem preço.

## Planilha [O 2026-12-16]
- "Camisas NoCorre, pedidos dos amigos", Google Planilhas, conta mariotto.sim (no Brave, abrir com ?authuser=4): https://docs.google.com/spreadsheets/d/1hwTtkrcYCx8xTMbSq_eDVHCLNHG4sPqB9gciH6Dp_5E/edit
- Colunas: Pessoa, Modelo, Foto, Preço que você falou, Preço do site, Taxa, Total a cobrar, Pix recebido (Sim/Não), Observação. Linhas 7 a 37: Samuel 3 (7 a 9), Felipe 10 (10 a 19), Matheus 4 (20 a 23), Miguel 14 (24 a 37; o dragão corintiano são 2 linhas, Premium 70 e 1.1 140). Topo: taxa por peça (B1, hoje R$ 0), peças para o atacado (6), peças com Pix, faltam, total recebido, custo, sobra, tudo em fórmula.
- Falta: ele preencher o preço real do site (coluna E), decidir a taxa (fixa por peça ou percentual), e testar a lista Sim/Não e os contadores do topo com dados de verdade (não testei depois das últimas inserções).
- Os nomes dos modelos fui eu que dei, olhando as fotos; ele confere.
- Fotos originais (PNG): `C:\sofia\cerebro\projetos\camisas-nocorre\fotos-felipe`, `fotos-miguel`, `fotos-matheus`. Na planilha entraram reduzidas (cerca de 520 px de altura).

## Técnica: foto dentro da célula do Planilhas [O 2026-12-16]
Colar pela área de transferência não funcionou. O que funcionou, pelo Brave com Claude in Chrome: (1) injetar na página um campo de arquivo oculto e mandar as fotos (JPEG pequenos, até uns 3,8 MB por vez, em `/home/claude`) com a ferramenta de upload; (2) por célula: caixa de nome, Inserir > Imagem > Inserir imagem na célula > Fazer upload; (3) no iframe do seletor (mesma origem), colocar o arquivo no campo de upload via DataTransfer e disparar `change`. Depois remover o campo oculto. As coordenadas dos menus mudam com a largura da janela.

## Próximos passos [D 2026-12-16]
1. Esperar a NoCorre (desconto, CNPJ, frete, prazo, Pix único).
2. Ele preenche a coluna E e escolhe a taxa.
3. Rascunho da mensagem aos amigos: preço fechado, taxa dita abertamente, prazo, Pix antes da compra, que é tailandesa. Só envia com OK dele.

## Atualização de 2026-12-16, tarde [S/O]
- Artefato "Camisas NoCorre" (claude.ai/artifact/SNXHu87henxbxvi4qGVVip, slug cd75c0dd-9973-45d2-a59d-49a8621fa3f9): uma camisa por tela e visão em blocos por pessoa, dados no banco do artefato (coleção `camisas`, config em `config/geral`). Ele preencheu preço do site, link e taxa de todas as 31 linhas. A planilha do Google ficou como estava na noite anterior (não é mais a base).
- Taxa por peça que ele pôs: R$ 10 em 25 peças e R$ 30 em 3 (Milan Emirates, Portugal e dragão Premium). Em todas as 28 peças dos amigos, preço do site mais taxa dá o preço que ele falou. Custo no site das 31 peças: R$ 3.655 (as 3 dele: R$ 295). Lucro máximo se vendesse as 28: R$ 340 (Felipe 100, Matheus 80, Miguel 160). Realista, com ~2 peças por amigo: R$ 60 a 100.
- Preços de atacado no site (a partir de 6 peças, mistura modelos e tamanhos): Retrô R$ 150, torcedor Milan R$ 50, jogador São Paulo R$ 130, Real Madrid R$ 90, Nacional Premium R$ 40.
- Frete (tela "Como quer receber", CEP 07080-020): 1 peça: PEX R$ 20, Sedex R$ 20,34, PAC R$ 27,82; 31 peças: PEX R$ 20, Sedex R$ 75,59, PAC R$ 84,47; buscar de Uber/99 é grátis (corrida por conta dele). PEX é transportadora que eu não conheço; mesmo valor com 1 ou 31 peças é estranho, confirmar com a NoCorre. Prazo prometido: até sáb 19/12 pagando até 13h de 17/12 (relógio é pressão de venda, ele não precisa disso).
- Sacola dele na NoCorre (Brave, conta que ele criou): 31 peças, subtotal R$ 3.655, nada pago. Tamanho M como placeholder (G na Barça listrada, GG no Neymar e no Real Madrid). Ele tem de trocar pelos tamanhos reais antes de comprar.
- Barça preta Cactus Jack saiu do estoque; o link de substituição é a "Barcelona listrada (jogador)" azul e grená, R$ 65: é outra camisa para o Felipe e o Miguel, eles têm de aceitar.
- Pendente: resposta da NoCorre (CNPJ, nota, PEX, desconto), tamanhos dos amigos, tirar da sacola o que ninguém confirmar, Pix só depois da resposta da loja.


## Estado final de 2026-12-16, 23:38 [S/O]
- Ele vai apagar a conversa 016; esta ficha, o artefato "Camisas NoCorre" e a sacola dele no Brave guardam tudo. Depois do WhatsApp da NoCorre (00:30) ninguém conferiu se a loja respondeu. Nada foi enviado aos amigos, nada foi pago, nenhum Pix.
- O relógio do PEX (pagar até 13h de 17/12 para chegar até 19/12) é pressão de venda. Pix dos amigos só depois da resposta da NoCorre e com tamanhos reais.
- Backup dos 31 registros do artefato (modelo, preço falado, preço do site, taxa, link, Pix) em `projetos/camisas-nocorre-dados.md` [2026-12-17].
