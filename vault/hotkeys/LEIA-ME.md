# Hotkeys

Atalhos globais do PC do Samuel. Versão 1 tem um só atalho.

## Scroll Lock: silenciar tudo
- Aperta **Scroll Lock**: muta **todos os microfones do Windows** e, se o app da câmera do celular (`vault\camera-celular`) estiver aberto, muta o microfone dele e **deixa a câmera preta**. Aperta de novo e volta tudo.
- Ao voltar, só desmuta os microfones que estavam ligados antes (um mic que você já deixava mudo continua mudo).
- Funciona sem o app da câmera: nesse caso só muta os microfones do Windows.

## Como aparece na tela
- **Ícone na bandeja** (perto do relógio, talvez dentro da seta "^"): verde = ao vivo, vermelho = silenciado, amarelo = só parte silenciada, cinza = nenhum microfone encontrado. Botão direito: silenciar/voltar, abrir o painel da câmera, sair.
- **Etiqueta vermelha** fixa no canto superior direito enquanto estiver silenciado.
- **Aviso rápido** no canto inferior direito a cada troca.
- Jogo em tela cheia exclusiva esconde etiqueta e aviso (o ícone e a tecla continuam funcionando); em janela sem borda aparecem.

## Como usar
1. Abra o `diagnostico.bat` **uma vez** para testar: ele lista seus microfones, muta todos por 3 segundos e restaura. Se aparecer erro, me mande o texto e o `hotkeys.log`.
2. Depois use o `iniciar.bat` (instala o que falta e abre o Hotkeys sem janela). Para abrir junto com o Windows, ponha um atalho do `iniciar.bat` em `shell:startup`.
3. Para trocar a tecla, edite `TECLA` no início do `hotkeys.py`.

## Limites conhecidos
- **Não foi testado no Windows**: a lógica (silenciar, voltar, lembrar quais mics estavam ligados, falar com o app da câmera) foi testada aqui com microfones simulados. A leitura dos microfones usa a biblioteca `pycaw`, a captura da tecla usa `keyboard` e o ícone/etiqueta usam `pystray`/`tkinter`; esses precisam ser confirmados no seu PC.
- "Todas as câmeras" aqui quer dizer a câmera do app do celular (que alimenta o OBS e a Câmera Virtual): ela vira imagem preta. Uma webcam USB comum não tem como ficar preta por fora; me avise se você tiver uma.
- O LED do Scroll Lock continua alternando sozinho e pode ficar fora de sincronia. O ícone e a etiqueta mostram o estado de verdade.
- Se um programa estiver rodando como administrador, o Windows pode impedir que o Hotkeys veja a tecla enquanto ele estiver em foco.
- Se o microfone for mutado pelo Windows e o programa tiver o próprio controle de mute (Discord, por exemplo), os dois são independentes: o Hotkeys muta no nível do Windows, que vale para todos.

## Arquivos
- `hotkeys.py`, `iniciar.bat`, `diagnostico.bat`, `hotkeys.log` (criado quando precisa registrar algo).
