# Otimização

## Método
1. Achar o problema: Shift+F2 (draw calls e triângulos da cena e das sombras), MicroProfiler (Ctrl+F6), console F9 (memória, LuaHeap, InstanceCount).
2. Esconder um grupo por vez (árvores, grama, sombra) e comparar FPS. O que mais devolve é o alvo.
3. Mudar uma coisa, medir de novo, guardar o antes.
4. Testar no aparelho mais fraco que se quer atender. O emulador do Studio serve para tela e controle, não para memória.

## Metas
- Quadro a 60 FPS: 16,67 ms para tudo.
- Orçamento citado por equipe do Roblox (2024): 500 draw calls e 500 mil triângulos na cena, interface abaixo de 150 draw calls, memória abaixo de 1,3 GB para celular de 2 GB.
- A página oficial usa como exemplo 1000 draw calls e 1 milhão de triângulos. São referências, não lei: medir no aparelho alvo.

## Desenho (o que a placa de vídeo sofre)
- Instancing: mesma malha e mesmo material saem em um draw call só. Subir cada malha uma vez e duplicar. Cor, tamanho e giro podem variar.
- Textura e decal diferentes quebram o agrupamento. Usar material nativo quando der. Textura até 512, a maioria até 256.
- Peças repetidas pequenas (kit de montar) valem mais que muitas malhas únicas.
- `MeshPart.RenderFidelity`: Automatic ou Performance.
- `CastShadow = false` em peça pequena, distante ou que se mexe. Poucas luzes, com alcance curto e `Shadows` desligado onde não aparece.
- Transparência 0 ou 1. Camadas meio transparentes custam caro.
- Partícula, beam, SurfaceGui e BillboardGui gastam draw call. Usar distância máxima.
- Terreno: muitos materiais no mesmo pedaço aumentam draw calls.

## Longe e escondido
- StreamingEnabled ligado em mundo grande. Usar `Persistent` o mínimo possível.
- O motor já esconde o que está fora da câmera e o que está tampado. Código próprio para isso quase sempre sobra. Em lugar fechado, sistema de salas ajuda.
- SLIM (`Model.LevelOfDetail`): para modelo parado. Não serve para o que o script ou o vento mexe.
- LOD próprio no cliente: trocar por versão simples com folga entre ida e volta (para não piscar), conferir poucas vezes por segundo e com limite por quadro.
- Reaproveitar modelos (pool) em vez de destruir e clonar toda hora.

## Física
- `Anchored` em tudo que não se mexe. `CanCollide`, `CanTouch`, `CanQuery` desligados em enfeite.
- `CollisionFidelity` Box ou Hull. Precise é o mais caro. Forma complexa: caixas invisíveis.
- Passo de física adaptativo.
- NPC: desligar estados que não usa, animar no cliente, não criar longe dos jogadores, NPC parado com AnimationController.

## Script
- Preferir evento a laço por quadro. Em laço, guardar referências fora e rodar a cada X segundos quando der.
- Trabalho pesado: fatiar com `task.wait()`, ou Parallel Luau se não mexe no DataModel.
- Muitas peças andando: `workspace:BulkMoveTo`.
- Desconectar eventos, destruir o que saiu, limpar tabelas por jogador no `PlayerRemoving`.
- `--!native` só onde a medição mostrar ganho.

## Rede
- Mandar só o que mudou, quando mudou, com limite de frequência. Abaixo de uns 50 KB/s recebidos.
- Efeito, tween e animação visual ficam no cliente.

## Carregamento
- `ReplicatedStorage` só com o que o cliente precisa na entrada. O resto no `ServerStorage`.
- `PreloadAsync` só para tela de carregamento e área inicial. `ReplicatedFirst` leve.

## Medido no nosso jogo (PC do Samuel, 10/12) [O]
- Mata: esconder árvores levou 39 para 91 FPS. Desligar sombra global levou 39 para 53, e 51 para 59 no meio do mapa. SOMBRA DAS ÁRVORES é o próximo teste (CastShadow nos níveis longe), ainda não feito.
- Meio do mapa: grama pesa quase igual às árvores (51 para 62 sem ela).
- Árvore completa 150 para 90: só 0 a 5 FPS.
- Trigo: tirar um quarto das touceiras quase não mudou. Perto custa uns 9 FPS. Vento não é o peso.
