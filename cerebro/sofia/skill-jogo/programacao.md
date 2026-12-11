# Programação, segurança e dados

## Estrutura
- Servidor manda. Cliente desenha e pede.
- `ServerScriptService` e `ServerStorage` para o que é só do servidor. Módulos compartilhados em `ReplicatedStorage`.
- Um módulo por assunto, nomes claros, tipos onde ajudam. `task.wait` e `task.spawn`, nunca `wait` e `spawn`.
- Marcar objetos com CollectionService em vez de caminho fixo.
- Com streaming, o cliente usa `WaitForChild` e aguenta a peça sumir.

## Segurança (todo RemoteEvent)
O cliente só diz o que quer fazer. O servidor confere, nesta ordem:
1. Quem é (o primeiro argumento do Roblox).
2. Tipo de cada argumento, inclusive NaN e tabela gigante.
3. Valor dentro do possível.
4. Se ele pode: dono, nível, distância, estado atual.
5. Frequência: limite por jogador.
Dano, preço, dinheiro e recompensa são calculados no servidor. Nunca `require` ou asset escolhido pelo cliente.

## Salvar dados
- `UpdateAsync`, não `SetAsync`, tudo dentro de `pcall` com nova tentativa.
- Se não carregou, nunca salvar por cima nem deixar jogar com dados em branco.
- Trava de sessão (um servidor por vez). A biblioteca mais citada é o ProfileStore; usar só com OK do Samuel.
- Salvar ao sair e no `BindToClose`, com versão no formato dos dados.
- Testar com um DataStore de teste.

## Testar
- Play de verdade, olhando console de cliente e servidor.
- Testar com dois jogadores o que passa por rede.
- Testar morrer, sair no meio, entrar de novo e apertar rápido.

## Antes de publicar (só o Samuel publica)
- Velocidades e vidas de teste voltaram ao normal (stamina 10x ainda está ligada).
- Remotes revisados, dados testados, celular testado, console sem erro.
