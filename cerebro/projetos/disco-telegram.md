# Disco Telegram + TeraBox (cofre pessoal de fotos e vídeos)

> Tipo: projeto | Criado: 2026-12-04 (conversa 008) | Teto: 15 KB

- Status: ativo desde 04/12. Fases 0 e 1 feitas e provadas em 04/12 (enviar e baixar um PNG de 0,1 MB com sha256 idêntico). Próxima: fase 2 (dividir e remontar arquivo grande).
- O que é: programa para o Samuel guardar as fotos e os vídeos pessoais dele. O Telegram é o destino principal (rápido) e o TeraBox é a cópia de segurança (lento, mas grande). Inspirado no TeleDisco (Xerife Tech), um .exe que monta o Telegram como unidade T: no Windows. [S 2026-12-04]
- Por que existe: ele não tem HD externo nem outro lugar para guardar as coisas; com HD ele nem faria isso. [S 2026-12-04]
- Onde: o código vai nascer em `C:\sofia\vault\disco-telegram\` (ainda não criada). Segredos ficam FORA de `C:\sofia`, porque o `salvar.bat` faz `git add -A` e manda tudo para o GitHub.
- Desenho da interface (galeria web local, dados de exemplo): artefato privado https://claude.ai/artifact/DF5usT4jmH7oHyVVun4doc (04/12). Ele aprovou o visual em 04/12, 23:29 ("gostei"), sem pedir mudanças. Só visual, sem código; a interface real vem depois das fases 2 a 4.
- Decisões dele [S 2026-12-04]: uso só pessoal; "igual ao original" (unidade no Windows no fim); Telegram + TeraBox; não rodar o .exe do vídeo.
- Regra da Sofia: eu nunca digito nem guardo chave da API, cookie, senha ou frase de criptografia. Ele coloca no PC dele.

## O que a ferramenta original é [O 2026-12-04, vi o vídeo, não rodei]
TeleDisco 0.9.2: login por QR code, cria um canal privado na conta, mostra "1 PB" na unidade T:, tem cache e miniaturas. Distribuído por MediaFire depois de seguir o criador no Instagram; o Windows barrou como "fornecedor desconhecido". Não confiar no .exe: o login por QR dá acesso à conta inteira. Projetos abertos parecidos: Teldrive, TeleDrive (dá para ler o código).

## Limites e fatos que valem para o desenho (fontes web, conferir antes de depender)
- Telegram: 2 GB por arquivo na conta grátis (4 GB no Premium). Usar blocos de até 1,9 GB para ter margem. Mandar como documento, nunca como foto (foto é comprimida).
- TeraBox grátis: 1 TB, 4 GB por arquivo, 500 arquivos no total, banda limitada, apagados somem em 10 dias. Sem API oficial: o jeito conhecido usa o cookie da conta, que expira, e pode quebrar quando o site mudar. Sem criptografia em que só o dono tem a chave.
- Conta do Telegram some por inatividade: o padrão citado varia por fonte (6 ou 18 meses). Conferir nas configurações e pôr o prazo máximo.
- Termos do Telegram: acumular dado demais é desencorajado (projetos parecidos avisam). Não sei o quanto fiscalizam.

## Riscos de ficar sem os arquivos [O 2026-12-04]
1. Conta do Telegram apagada por inatividade, banida ou perdida (chip, invasão).
2. TeraBox mudar o site e o módulo quebrar, ou a conta sumir.
3. Bug nosso: índice perdido, e os pedaços ficam sem como remontar.
4. Perder a frase de criptografia: sem ela, nada abre. Solução: papel guardado e uma pessoa de confiança sabendo onde está.
Como não há HD, a segurança vem de ter DUAS nuvens independentes e de verificar as cópias de tempos em tempos. Isso reduz, não zera, o risco. Quando ele puder, um HD externo de terceira cópia melhora muito.

## Plano

### Desenho
- Formato único de bloco (até 1,9 GB) que serve aos dois destinos. Arquivos pequenos são agrupados em pacotes (resolve o limite de 500 arquivos do TeraBox: 500 blocos de 1,9 GB cabem em cerca de 950 GB). Arquivo grande é dividido em pedaços.
- Cada bloco é criptografado no PC antes de sair (biblioteca `cryptography`, chave derivada de uma frase do Samuel). Nada em texto aberto no Telegram nem no TeraBox.
- Índice em SQLite: arquivo, blocos, hash SHA-256 de cada um, id da mensagem no Telegram, caminho no TeraBox, estado de cada destino. Uma cópia criptografada do índice é enviada aos dois destinos a cada mudança.
- Destinos com a mesma interface: `Telegram` (biblioteca Telethon, conta do Samuel, canal privado só dele) e `TeraBox` (módulo isolado; se falhar, o resto continua).
- Fila em segundo plano: sobe primeiro no Telegram; o TeraBox recebe depois, devagar. Cada bloco tem estado: pendente, ok, falhou.
- Verificação: de tempos em tempos baixa um bloco de amostra de cada destino e compara o hash.
- Interface: começa por linha de comando, depois uma janelinha, e só no fim a unidade no Windows (precisa do driver WinFsp, a confirmar se serve).

### Fases (cada passo de até 30 minutos)
0. Teste à mão: criar um canal privado no Telegram, mandar 1 arquivo como documento e baixar. [FEITO pelo Samuel em 04/12, 23:10; ele não achou onde ver o prazo de inatividade]
1. Telegram: enviar e baixar um arquivo pequeno por programa. [FEITO 04/12, 23:25: `cofre_fase1.py`, PNG de 0,1 MB, id 2, conferência sha256 OK; sessão em `.cofre`; api_id e api_hash no Bitwarden]
2. Telegram: dividir e remontar um arquivo maior que 1,9 GB, com hash conferido.
3. Criptografia e índice (SQLite), mais a cópia do índice dentro do Telegram.
4. Empacotar pastas de fotos em blocos.
5. TeraBox: módulo isolado por cookie, só enviar e baixar um bloco de teste.
6. Fila em segundo plano e verificação por amostra.
7. Janelinha simples.
8. Unidade no Windows (WinFsp), se ainda fizer sentido.
Pontos de parada: depois da fase 3 já existe um cofre usável só no Telegram; depois da 6, já tem backup.

### Segredos (nunca no cérebro nem no GitHub)
`api_id` e `api_hash` do Telegram (ele gera em my.telegram.org com a conta dele), arquivo de sessão, cookie do TeraBox e frase de criptografia ficam em uma pasta fora de `C:\sofia` (por exemplo na pasta do usuário), e o `.gitignore` ganhou linhas de proteção. O código lê esse arquivo local.

## A conferir antes de construir [D]
- Se a conta grátis aceita mesmo os 2 GB por arquivo hoje, e se a API da conta de usuário tem limites de velocidade.
- Qual o prazo de inatividade que vale hoje para apagar a conta.
- Se o WinFsp serve e como ligar ao Python.
- Se o módulo do TeraBox por cookie funciona hoje.
- Idade mínima e termos do Telegram para a conta dele (não conferi).
- Os pontos fracos que levantei com ele: depender de um uso que os termos desencorajam; ser mais um projeto que para no meio (ver hipótese em `notas-para-mim.md`, 29/11). Um passo pequeno e um marco usável cedo ajudam contra isso.

## Próximo passo
Fase 2: dividir um arquivo maior que 1,9 GB em pedaços, enviar e remontar com hash conferido. Usar um vídeo de teste de 2 a 3 GB, numa sessão de dia (ele já tinha ido tarde). Ainda pendente: prazo de inatividade ficou em 24 meses [S 2026-12-04].
## Nota de 11/12/2026
- Telegram aceita 2 GB por arquivo e os vídeos dele têm de 1 a 6 GB; o TeraBox grátis baixou a cerca de 107 KB/s no teste. Ele escolheu o notebook da avó como depósito dos vídeos do celular; este cofre segue para o resto. [S/O 2026-12-11]
