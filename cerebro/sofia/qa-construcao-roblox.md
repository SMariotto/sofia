# QA de construção por código (Roblox Studio)

Skill da Sofia. Vale antes de mostrar qualquer estrutura, cenário ou prop ao Samuel. Ele já apontou todos os erros abaixo, então revisar antes poupa uma rodada.

## Erros que já aconteceram
1. **Peça solta ou flutuando.** Escoras, braços de guincho, varais e lanternas com a ponta sem tocar em nada. Calcular as extremidades por pontos de apoio (CFrame.lookAt entre dois pontos), nunca por ângulo no olho.
2. **Peça atravessando outra.** Postes saindo do telhado, cercas de quintais vizinhos cruzadas, persiana invadindo o batente da porta, lintel acima do beiral. Rodar GetPartsInPart entre objetos de pastas diferentes e corrigir até zerar os cruzamentos reais.
3. **Fresta mostrando o outro lado.** Porta menor que o vão do batente, painel de janela com folga. Alargar a folha para ficar por baixo do batente e pôr um interior escuro opaco dentro das casas.
4. **Faces coplanares piscando.** Duas faces no mesmo plano e mesma direção. Afastar 0.02 a 0.05 stud.
5. **Mato do terreno atravessando piso, degrau e pedra.** Pintar o terreno sob a peça (Ground), mas só sob ela. Pintar o quintal inteiro deixa manchas escuras.
6. **Deck ou rampa com vão embaixo.** Estender até o terreno medido, não até um número fixo.
7. **Cilindro com eixo errado.** O eixo do Cylinder é X. Roda de carroça, tora de lenha e balde precisam girar o CFrame para o eixo certo, senão ficam em pé ou de lado.
8. **Pivot do Model desatualizado.** Mover peça por peça não move o WorldPivot. Depois disso GetPivot erra e tudo calculado a partir dele sai deslocado (já gerou uma caixa preta gigante fora da casa).
9. **Colisão errada.** Cerca e corrimão com CanCollide falso deixam atravessar. Mas confirmar que sobra passagem nos degraus e portões.
10. **Excesso.** Postes demais, bancos soltos, objetos sem motivo. Cada peça precisa de uma razão visível. Na dúvida, tirar.
11. **Placas.** Texto pequeno e legível, placa proporcional ao personagem (5.5 studs), nada de cunha esticada.
12. **Módulo em cache.** require guarda o Source antigo. Para recarregar, clonar o ModuleScript, trocar a Source e usar o clone.
13. **Escala e detalhe da v1.** Três vezes a v1 saiu pequena e lisa. Antes de construir, comparar com o personagem (5.5 studs): porta de 6 a 7 de altura, cabana de caçador por volta de 20 x 16, parede de 9 a 10. Cada peça grande leva ao menos 3 camadas de detalhe (forma, material com variação, desgaste ou uso). Peça minúscula solta no chão continua proibida.
14. **FillBlock de terreno.** Arredonda ao voxel de 4 studs. Para caminhos e nivelamento usar ReadVoxels/WriteVoxels e medir com raycast; pintar com ReplaceMaterial.

15. **Faces coplanares (peças piscando).** Duas peças com a mesma face no mesmo plano brigam e piscam. Varredura: para cada par de blocos paralelos, achar faces do mesmo lado a menos de 0.04 de distância com sobreposição; engordar a menor 0.06 para fora, ou mover 0.05. Telhas: sem sobreposição lateral, e cada fileira sobe ~0.1 na normal.
16. **Algo no meio da porta.** Soleira ou viga baixa que atravessa a abertura. Raycast horizontal em várias alturas pela porta e testar andando com MoveTo.
17. **Escada que não funciona.** Degraus sem colisão não sobem. Usar TrussPart invisível junto da escada e testar subindo; o topo da escada deve passar do piso.
18. **Interior com escala errada.** Mesa na altura do ombro do personagem é grande demais; mobília a ~55% do que sai por padrão numa casa grande.
19. **Luz estourada e luz dentro da viga.** PointLight forte e peça Neon estouram o brilho. Brilho ~0.7, sem sombra, e luminária como peça completa pendurada por baixo da viga, não embutida.
20. **Raios de roda.** Rotacionar em torno do eixo da roda (CFrame.fromMatrix com Z no eixo), não em X do mundo.

## Rotina antes de mostrar
1. Parar o Play se estiver rodando (a Edit datamodel some).
2. Rodar a checagem de cruzamentos e corrigir.
3. Tirar fotos de pelo menos 3 ângulos de cada peça nova, incluindo de cima e rente ao chão.
4. Procurar especificamente os itens da lista acima.
5. Só então enviar as fotos e perguntar se ele aprova.
6. Quando o Samuel mandar prints sem texto, numerar cada um, dizer o que entendi e marcar o que foi palpite.

## Para o futuro
Atualizar esta lista a cada rodada de correções. Depois de várias estruturas, montar um agente revisor que varra o jogo inteiro com estas checagens e devolva só a lista de problemas.
