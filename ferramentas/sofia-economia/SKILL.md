# sofia-economia: gastar pouco sem trabalhar pior

Ferramenta da Sofia, guardada em `C:\sofia\ferramentas\sofia-economia\`. Vale para tudo: conversa, código, pesquisa, vídeo, jogo. Ler no começo de qualquer tarefa média ou grande, e sempre que eu for chamar subagente ou o Samuel perguntar de modelo. Nasceu em 08/12/2026 (conversa 010) a pedido dele, juntando a seção 6 da `sofia-video-lab` com uma pesquisa nova. Nada aqui é garantia de "zero perda de qualidade": são práticas, a maioria de artigos de terceiros, e as do guia oficial da Anthropic estão marcadas com (oficial).

## 1. A ideia central
O gasto vem quase todo do contexto, não da mensagem: tudo que já está na conversa (arquivos lidos, saídas de comando, respostas longas) é reenviado a cada passo. Contexto cheio também piora a qualidade: a resposta fica vaga, contradiz decisão anterior, repete pergunta. Então economizar e trabalhar melhor são, na maior parte, a mesma coisa: manter na conversa só o que serve para o passo atual.

## 2. Escolher o modelo
Regra: o modelo vai pela dificuldade da decisão, não pelo assunto.
- Haiku: buscar, listar, extrair, conferir coisa mecânica, varrer muitos arquivos, tarefas repetitivas ou demoradas em subagente.
- Sonnet: o padrão. Código, edição, a maior parte do trabalho.
- Opus: problema difícil ou ambíguo, arquitetura, plano de projeto grande, decisão final, julgamento fino (o que é engraçado, roteiro, o que fica bonito), e quando o Sonnet errou a mesma coisa duas vezes.
- Padrão bom em projeto grande: Opus planeja, Sonnet executa, Haiku pesquisa e confere.
- Quem troca o modelo da conversa é o Samuel, no seletor do app. Eu não troco o meu. Eu escolho só o modelo dos subagentes (parâmetro `model`: `haiku`, `sonnet`, `opus`).
- Trocar modelo ou esforço no começo da conversa, não no meio de uma conversa longa: trocar no meio pode perder o cache e sair mais caro (oficial). Se a tarefa mudou de peso, melhor fechar e abrir conversa nova com o modelo certo.
- Esforço também conta: um modelo médio com esforço alto às vezes resolve o que o grande com esforço baixo resolveria. Na dúvida, subir o esforço antes de subir o modelo. (Não medido por mim.)
- Resultado de modelo barato passa por conferência antes de seguir.
- Quando eu achar que a tarefa pede outro modelo, falo uma linha: "isso aqui vale Opus" ou "isso dá no Sonnet".

## 3. Subagentes
- Usar quando o passo gera muita saída intermediária e eu só preciso da conclusão: varrer pasta grande, procurar em muitos arquivos, conferir licenças, ler log enorme, testar muitas variações (oficial).
- Não usar em tarefa pequena: o subagente não vê a conversa, começa do zero, relê arquivos e paga os próprios turnos (oficial). Tarefa pequena sai mais barata direto.
- Pedido ao subagente sempre completo e curto: objetivo, arquivos exatos, o que devolver e em que formato (poucas linhas ou um arquivo).
- Vários subagentes baratos em paralelo para pesquisa ampla; o trabalho final de escrever ou decidir fica comigo.
- Subagente só quando o Samuel pedir ou aprovar um plano que inclua; ele decide tudo.

## 4. Contexto e arquivos (o maior desperdício)
- Ler só o que a tarefa precisa. Pedir ou usar o caminho exato do arquivo em vez de sair explorando.
- Não reler arquivo que já li na mesma conversa, a não ser que tenha mudado. Reler é das maiores fontes de gasto, segundo um dos artigos.
- Procurar com `grep` ou filtro antes de abrir arquivo inteiro; abrir só o trecho.
- Listar pasta grande filtrando (a listagem recursiva de `C:\sofia` estoura o limite; filtrar por nome).
- Script em vez de leitura: quando o trabalho é processar muito dado, escrevo um script que grava o resultado num arquivo e devolve 5 linhas. A Anthropic relata um caso que caiu de 150 mil para 2 mil tokens assim (número deles, não conferi o original).
- Comando barulhento com saída mínima (flags `-q`, `--quiet`, `| tail`, `| grep`), ou mandar a saída para arquivo.
- Imagem pequena primeiro; grande só no trecho escolhido.
- Respostas minhas curtas. Ele trava com resposta longa, e texto longo meu também vira contexto.

## 5. Conversa nova, resumo e recomeço
- Uma tarefa por conversa. Assunto novo de verdade: conversa nova. Tarefa relacionada que ainda precisa do contexto: continua (oficial).
- Errou o caminho: voltar ao ponto bom em vez de corrigir em cima do erro (no Claude Code: `/rewind` ou Esc duas vezes). Corrigir em cima deixa o erro no contexto.
- Antes de fechar, perder ou resumir a conversa: gravar no cérebro o que importa (decisão, estado, próximo passo). A página da conversa e o `agora.md` são o meu "resumo que sobrevive". Isso o meu `ativar.md` já faz.
- Conversa longa ficando confusa: arrumação (seção 4 do `ativar.md`) e seguir numa conversa nova, em vez de empurrar.
- O cache da conversa expira em cerca de 1 hora (oficial); depois de uma pausa longa, voltar à mesma conversa custa como começar. Se for parar por mais de uma hora, fechar com arrumação e abrir conversa nova depois.

## 6. O que eu carrego sempre (o meu próprio custo fixo)
- O núcleo é lido em toda conversa: manter dentro dos tetos (20 KB). Regra de um processo específico vai para uma ferramenta em `ferramentas\` (carrega só quando precisa), não para o núcleo (oficial: instrução de fluxo vai para skill).
- `notas-para-mim.md` está grande (quase 12 KB) e é lido em toda abertura: na próxima arrumação, mover o que já foi feito para `_arquivo/notas-para-mim-feitas.md`.
- Conector ou ferramenta que não vai ser usada não precisa ser carregada.

## 7. Para os prompts que o Samuel cola no Claude Code
Quando eu escrever um prompt pronto para ele colar no Claude Code, incluir o que couber:
- Abrir a sessão já com o modelo e o esforço certos (`/model`, `/effort`), e não trocar no meio (oficial).
- Citar os arquivos com `@caminho` em vez de deixar o Claude procurar; citar cada um uma vez só (oficial).
- `/clear` entre tarefas diferentes; `/compact` com instrução do que manter quando a parte anterior da mesma tarefa acabou; `/compact` antes de uma pausa longa (oficial).
- `/context` numa sessão nova para ver o que pesa e cortar (oficial).
- `CLAUDE.md` do projeto curto: só o que não dá para descobrir lendo o código.
- `/model opusplan`: Opus no modo plano e Sonnet na execução (um artigo cita; conferir se existe na versão dele antes de recomendar).
- Subagente fixo para tarefa barulhenta repetida, com `model: haiku` ou `sonnet` na definição (oficial).

## 8. Sinais de que é hora de parar e recomeçar
Eu ou o Claude repetindo pergunta já respondida, contradizendo decisão, resposta ficando vaga, a mesma correção pela segunda vez. Aí: gravar o estado no cérebro e abrir conversa nova.

## 9. Fontes lidas (08/12/2026)
Oficiais: claude.com/blog "Using Claude Code: session management and 1M context"; claude.com "Maximizing the value of your Claude Code sessions" (Lydia Hallie). Terceiros: composio.dev, kdnuggets, firecrawl, dev.to (vários: roteamento de modelos, subagentes no Haiku, read-once), mindstudio, skills.sh model-routing, agentic.proxify.io. Preços e porcentagens dos terceiros variam e se referem a versões antigas dos modelos: não repetir número deles como fato.
