# Skill: modelar item em 3D (Sofia)

Abrir antes de modelar qualquer item ou estrutura. Nasceu em 2026-12-11 (machado e lampião), quando o Samuel disse que ficou muito melhor que o de sempre. [S/O 2026-12-11]

## O método
1. **Desenho 2D primeiro.** O símbolo do item (silhueta simples) vem antes. As curvas dele viram o contorno do modelo, então ícone e item ficam iguais.
2. **Blender por código** (`pip install bpy`), nunca peças soltas no Studio para item de mão. Três ferramentas: `chapa` (contorno com espessura que afina no fio), `torno` (perfil girado: lampião, pote, garrafa) e `tubo` (cabo, alça, haste, argola, voltas de couro).
3. **Um material por parte** (madeira, couro, ferro, aço, latão), chanfro pequeno e sombra suave. Detalhe que dá vida: rebite, cunha, voltas, ponta engrossada. Entre 3 e 6 mil triângulos.
4. **Prévia em Cycles** de frente e de 3/4, ao lado do símbolo. Mostrar antes de subir.
5. **Duas versões quando houver dúvida:** limpa (só cor e material do motor, sem textura) e gasta (manchas por ruído, cozidas numa textura 1024: veio, ferrugem fraca, risco, lasca no fio). Ferrugem forte vira camuflagem.
6. **Subir** como Model (GLB) no grupo, só com OK. Pasta aceita pelo Studio: `C:\sofia\jogo-roblox\texturas`. Entra com `InsertService:LoadAsset`.
7. **No jogo:** chega girado 180 graus; 1 unidade = 1 stud; vidro é Neon com transparência. `SurfaceAppearance` criada por script saiu branca e brilhando: usar `TextureID`. A luz do jogo estoura o aço claro, conferir em Play.

## Arquivos
- `modelar.py`: as ferramentas, o machado, o lampião e o render. `python3 modelar.py machado lampiao`.
- `gastar.py`: versão limpa por material e versão gasta com textura.
- Os caminhos de saída (`OUT`) são da nuvem: ajustar antes de rodar.
- Modelos salvos: `C:\sofia\jogo_arte\modelos\v1\`.
