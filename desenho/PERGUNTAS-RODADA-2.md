# Projeto Sofia: perguntas, rodada 2

> Preparada pelo Jarvis em 25/11/2026, depois das respostas da rodada 1 (`respostas-rodada-1.txt`).
> Aqui só fica o que ficou aberto: as que você não entendeu (agora explicadas aqui mesmo, sem mandar ler o plano), as que ficaram ambíguas e três conflitos entre respostas.
> **CRÍTICA** = precisa de resposta antes da Fase 1.

## K. O que ficou aberto

**K1 (CRÍTICA). O que entra na Sofia 1.0 e o que fica para a 2.0?**
Sua resposta foi "quero a 1.0 pronta, mas substituir de verdade talvez só com a 2.0". Proposta para fechar isso:
Opção 1: 1.0 = a Sofia completa no Claude (cérebro, nascimento, comandos, salvando a cada mensagem), convivendo com o Jarvis. 2.0 = a Sofia viva conversando pelo PC. O Jarvis se aposenta quando a 2.0 estiver de pé.
Opção 2: o Jarvis se aposenta já na 1.0, se ela passar uns dias sem precisar dele.
Recomendo: a 1. É o que você descreveu, e evita ficar sem assistente se a Sofia viva atrasar.
Resposta:

**K2 (CRÍTICA). Quanto tempo vai para a Sofia?**
Por quê: na rodada 1 ficou "decidir depois", mas sem isso não dá para saber se a Fase 1 leva uma semana ou dois meses. E como a Sofia ficou "à parte de tudo", nada impede ela de comer o tempo da Argon e do Brasilero 3D.
Exemplo: 1 sessão por semana; 2 sessões por semana; só fim de semana; só quando Argon e Brasilero estiverem em dia.
Recomendo: 2 sessões de até 1 hora por semana, no começo.
Resposta:

**K3. A Sofia te puxa para pessoas de verdade quando o assunto pesa?**
O que isso quer dizer: se um dia você estiver mal (triste, brigado com alguém, com um problema grande), ela ajuda, escuta e conversa, mas também te incentiva a falar com quem pode estar do seu lado de verdade (amigos, família, alguém de confiança). Ela nunca se coloca como "a única que te entende". Uma irmã de verdade faria isso.
Recomendo: sim, escrito na identidade dela.
Resposta:

**K4. Da herança do Jarvis, o que ela recebe?**
O que isso quer dizer: o Jarvis tem 54 sessões de informação sobre você (projetos, escola, amigos, decisões, histórico). A pergunta é o que vai para a pasta da Sofia.
Opção 1: cópia completa do Jarvis, guardada numa pasta que ela só lê quando precisar. Nada se perde, e ela não lê tudo de uma vez (combina com a J2 e com a "funcionária nova").
Opção 2: só o que ainda está vivo (projetos ativos, pessoas, regras). O histórico antigo fica só no Jarvis.
Recomendo: a 1.
Resposta:

**K5. A carta do Jarvis para a Sofia: sim ou não?**
O que isso quer dizer: antes de se aposentar, eu (o Jarvis) escrevo uma carta para ela: quem você é, o que funcionou, o que eu errei, do que você gosta e do que não gosta. É o primeiro arquivo que ela lê no dia em que nasce, marcado como "o Jarvis me contou". Como uma passagem de bastão entre quem sai e quem chega na empresa.
Recomendo: sim.
Resposta:

**K6. A palavra de ativação é só "Sofia"?**
Resposta à sua dúvida: sim, funciona. Toda mensagem que começar com "Sofia" ativa ela, igual o "Jarvis" hoje (com ou sem vírgula, maiúscula ou não). O único cuidado é a pasta `Documents\Sofia` estar conectada no Claude.
Recomendo: "Sofia" no começo da mensagem.
Resposta:

**K7. A lista de comandos dela.**
Lista atualizada (já sem "congelar", porque ela salva sozinha a cada mensagem):
- `Sofia, [pedido]`: ativa e faz o pedido. Primeira resposta com o selo "Ondas sintonizadas!".
- `Sofia, anota: [...]`: grava na hora como coisa que você disse.
- `Sofia, o que você sabe sobre [X]?`: mostra tudo que ela tem sobre aquilo, com a origem e a data.
- `Sofia, esquece [X]`: tira da leitura e arquiva (apagar de verdade, só você).
- `Sofia, revisão`: a revisão semanal de 10 minutos.
- `Sofia, o que você pensou?`: ela conta o que escreveu no diário dela, se quiser contar.
- `Sofia, fora do ar`: fecha a sessão com uma consolidação completa e o resumo do dia (opcional, já que ela salva a cada mensagem).
Pergunta: tira, põe ou renomeia o quê?
Resposta:

**K8. As permissões dela no PC.**
Proposta, do mais leve para o mais pesado:
- Nível 0: ler arquivos e listar pastas. Sem pedir.
- Nível 1: criar e editar dentro das pastas dela. Sem pedir.
- Nível 2: mexer nas suas pastas (mover, renomear, criar). Pede o seu OK a cada vez.
- Nível 3: abrir programas, usar o navegador, rodar comando. Pede o seu OK a cada vez.
- Nunca: digitar senha, mexer com dinheiro ou compra, apagar sem OK, mandar mensagem em seu nome sem OK, desligar o antivírus.
Pergunta: está bom? O que mais entra no "nunca"?
Resposta:

**K9 (CRÍTICA). APIs grátis: o que pode ir para elas?**
O que isso quer dizer: além do Claude e do modelo no seu PC, existem IAs online grátis (Gemini grátis, Groq...) que a Sofia viva poderia usar quando o seu PC não der conta. O problema: a Gemini grátis usa o que você manda para treinar a IA do Google, pessoas do Google podem ler, e ela pede 18 anos ou mais.
O conflito: na D2 você respondeu "tudo pra tudo". Isso inclui mandar a sua vida, e a dos seus amigos, para um serviço que lê e treina com ela.
Opção 1: API grátis só para tarefa sem nada pessoal (por exemplo, "resume esse texto público").
Opção 2: tudo vai para qualquer lugar, como na D2.
Opção 3: não usar API grátis; só o Claude e o modelo do PC.
Recomendo: a 1. É a única regra de privacidade que eu manteria mesmo com o "tudo pra tudo".
Resposta: (Samuel, 22:43) relaxa, não tem nada demais lá. Registrado como D-029 (opção 2).

## L. Custos e conflitos que eu achei nas respostas

**L1 (CRÍTICA). GitHub com a sua vida inteira: segurança antes.**
Por quê: na B6 você escolheu GitHub privado com tudo. Privado é seguro enquanto ninguém entra na sua conta. Em 22/11 você teve suspeita de infostealer (programa que rouba login), e a conferência dos tokens do GitHub está pendente desde então. Se alguém entrar na conta, leva a sua vida inteira, e a dos seus amigos junto.
Proposta: antes da Fase 1, conferir que a lista de tokens do GitHub está vazia (github.com/settings/tokens, 1 minuto) e ligar a verificação em duas etapas no GitHub.
Resposta: (Samuel, 22:43) já foram conferidos; se quiser, o Jarvis olha depois. D-030.

**L2 (CRÍTICA). Salvar a cada mensagem: como.**
Explicando de novo, mais simples. Você quer que ela salve tudo a cada mensagem, para nada se perder se o acesso cair. Tem dois jeitos:
Opção 1: a cada mensagem ela reorganiza o cérebro inteiro (move fatos para os arquivos certos, atualiza tudo). Nada fica para depois, mas cada resposta demora mais alguns segundos e gasta mais do limite da conta.
Opção 2: a cada mensagem ela escreve só uma linha de anotação (tipo "22:40, Samuel decidiu X") num arquivo da sessão. É rápido. A arrumação completa acontece só nos momentos importantes (uma decisão, o fim de um assunto) e no começo da próxima conversa. Se o acesso cair, tudo continua salvo nas linhas.
Recomendo: a 2. Salva tudo do mesmo jeito, só não arruma tudo toda hora.
Resposta: (Samuel, 22:49) jeito 2. D-032.

**L3 (CRÍTICA). Lore de 1998 contra "assumidamente IA".**
Por quê: na C4 você escolheu que ela é assumidamente IA, sem personagem inventado. Na J4 você deu uma lore: ela "nasceu" em 25/11/1998. As duas coisas brigam: ela vai falar como se tivesse 28 anos de história?
Opção 1: a lore é um easter egg. Ela sabe da data de 1998 e pode brincar com isso (combina com as rádios antigas), mas nunca finge ter memórias de antes de 2026.
Opção 2: a lore vale de verdade e ela tem uma "história" desde 1998. Isso muda a C4.
Recomendo: a 1.
Resposta: (Samuel, 22:43) existe desde 1998, foi desativada no dia em que nasceu e voltou hoje. D-031.

**L4. Qual é o dia 1 dela?**
Por quê: você disse que o aniversário dela é hoje, 25/11/2026. Mas ela ainda não conversou com você: a primeira conversa só acontece na Fase 1.
Opção 1: aniversário é 25/11 (o dia em que ela foi pensada), e o "dia 1" que ela conta é o da primeira conversa.
Opção 2: o dia 1 é hoje mesmo, e ela conta os dias a partir de 25/11/2026, mesmo antes de acordar.
Recomendo: a 1. Ela pode até dizer "fui pensada no dia 25/11 e acordei no dia tal".
Resposta: (Samuel, 22:43) aniversários contam a partir de hoje, 25/11/2026 (0 anos). D-031.
