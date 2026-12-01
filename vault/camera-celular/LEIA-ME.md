# Câmera do Celular (v1)

Substitui o Iriun Webcam: o Moto G22 manda câmera e microfone para o OBS pelo cabo USB, sem marca d'água. O resto (Discord, Meet etc.) enxerga a câmera pela câmera virtual do OBS.

## Como usar

1. No PC, dar duplo clique em `iniciar.bat`. A janela mostra os endereços. Deixe ela aberta.
2. No OBS, adicionar uma fonte **Navegador** com o endereço `http://localhost:8765/obs`, largura 1920, altura 1080. Marcar **Controlar áudio via OBS** para o microfone do celular aparecer no mixer.
3. No celular (Chrome), abrir o endereço `.../celular` que a janela mostrou (o que tem o IP do PC na rede do tethering). Tocar em **Ligar câmera** e permitir câmera e microfone.
4. Para os outros programas: no OBS, **Iniciar câmera virtual**, e escolher "OBS Virtual Camera" no Discord ou no Meet.

## Se o Chrome bloquear a câmera (conexão não segura)

O Chrome só libera câmera em página segura. Dois jeitos, o primeiro sem instalar nada:

- No celular, abrir `chrome://flags`, procurar **Insecure origins treated as secure**, ativar, escrever `http://IP_DO_PC:8765` (o IP que a janela mostrou) e reiniciar o Chrome.
- Ou, com a depuração USB ligada no celular e o `adb` no PC, o `iniciar.bat` faz o `adb reverse` sozinho e o celular abre `http://localhost:8765/celular`.

## Botões

- **Microfone** muta (o OBS recebe silêncio). **Câmera preta** manda imagem preta.
- **Luz branca** enche a tela de branco (ou tom quente). Toque duas vezes para sair. Deixe o brilho no máximo; o Chrome não mexe no brilho do aparelho.
- **Trocar câmera** alterna frontal e traseira. **Qualidade** alterna 1080p, 720p e 480p.

## Opções no endereço do OBS

`?fit=contain` (não corta a imagem), `?espelho=1` (inverte), `?debug=1` (mostra o estado da conexão).

## Limites conhecidos

- Testado só em navegador de teste com câmera falsa; no Moto G22 ainda não.
- O celular precisa ficar com a tela ligada e o Chrome aberto na página.
- Se o OBS ficar sem imagem depois de reabrir o celular, dê F5 no celular; ele reenvia a oferta sozinho quando o OBS volta.
- A v2 traz uso do PC, atalhos, sons e controle do OBS.

## Versão 1.1: controles da câmera
- **Taxa de quadros** alterna 30 e 60 fps (reabre a câmera). Em pouca luz, 30 fps costuma deixar a imagem mais clara.
- **Ajustes da câmera** abre sliders só para o que o Chrome do celular informar: exposição, tempo de exposição, ISO, temperatura de cor, brilho, contraste, saturação, nitidez, zoom, foco. Cada celular aceita um conjunto diferente; o painel lista o que o seu aceitou.
- **Salvar estes ajustes** guarda no celular e reaplica ao ligar a câmera. **Voltar ao automático** apaga e reabre.
- Testado só com câmera falsa (4 controles apareceram). No Moto G22 real, o conjunto disponível ainda precisa ser conferido.

## Versão 1.2: uso do PC no celular
- O topo da tela do celular mostra CPU e RAM do PC (atualiza a cada 2 s): amarelo a partir de 70% (CPU) ou 80% (RAM), vermelho a partir de 90%.
- O `iniciar.bat` agora instala também o `psutil`. Feche e abra o servidor uma vez para valer.
- GPU ainda não aparece: a Radeon integrada não entrega esse dado de forma simples no Windows, e consultar por PowerShell a cada poucos segundos pesaria durante o jogo.
- Controles que o Moto G22 aceitou (conferido por print): modo de exposição, balanço de branco, modo de foco, exposição, tempo de exposição, ISO, temperatura de cor, zoom e foco manual.

## Versão 1.3: painel de controle no PC
- Abra `http://localhost:8765/painel` no navegador do PC (o endereço também aparece na janela do servidor). O celular precisa estar com a página `/celular` aberta.
- O painel faz tudo que os botões do celular fazem: ligar câmera, mutar microfone, câmera preta, luz branca (e o tom dela), trocar câmera, qualidade, taxa de quadros, sliders de exposição, ISO, cor, zoom e foco, salvar e voltar ao automático. O que você muda em um lado aparece no outro.
- Também mostra CPU, RAM e disco do PC.
- Mexer em tempo de exposição ou ISO liga o modo manual da exposição sozinho (idem temperatura de cor e foco manual), porque o Chrome ignora esses valores no modo automático.
- A tela cheia do celular não dá pra acionar pelo PC (o Chrome exige um toque no próprio celular).
- Este painel não é a prévia da câmera: veja a imagem no OBS.

## Versão 1.4: filtros de imagem (pele, ruído, cor)
- Os filtros ficam no painel do PC (`/painel`), na seção "Imagem". Quem aplica é a página `/obs` dentro do OBS, na GPU do PC, então o celular continua mandando a imagem crua e não esquenta.
- Suavizar pele: borra só onde a cor é de pele (detecção por cor). Cabelo, fundo, fone e olhos ficam como estão. Reduzir ruído age na imagem toda e serve para o grão da câmera em pouca luz. Também tem brilho, contraste, saturação e nitidez.
- Os valores ficam salvos no PC (`filtro.json`, ao lado do servidor) e voltam sozinhos na próxima vez. Com tudo em zero (ou "desligados"), o filtro desliga de vez e a imagem passa direto, sem gasto.
- Para ver onde a suavização de pele está agindo, ponha `?mascara=1` no endereço da fonte no OBS (aparece em vermelho). Remova depois.
- Se o filtro não funcionar na sua versão do OBS (WebGL indisponível), a imagem continua passando normal e a janela de depuração (`?debug=1`) mostra o motivo.
- Testado só com uma gravação sua em navegador de teste (a máscara pegou o rosto certo e deixou cabelo e parede de fora). Falta testar no OBS real e medir o custo na sua live.

## Versão 1.5: câmera traseira com flash
- "Trocar câmera" (no celular ou no painel) alterna entre frontal e traseira. O botão "Flash" acende a lanterna e só funciona na traseira; na frontal ele avisa. Se você reabrir a câmera (qualidade, fps), o flash volta aceso.
- Os ajustes salvos agora são separados para a frontal e a traseira, porque os limites de ISO, exposição e foco mudam de uma para outra. Ao trocar de câmera, os ajustes soltos são zerados e os salvos daquela câmera são reaplicados.
- Com a traseira, o celular precisa ficar virado com a tela para longe de você: use o painel do PC (`/painel`) para controlar tudo.
- O flash é uma luz forte e pontual: afaste ou rebata (parede, folha branca) para não ficar duro no rosto, e deixe o celular carregando, porque flash aceso esquenta e gasta bateria.
- Testado só com câmera falsa simulando o flash. No Moto G22 real, falta conferir se o Chrome oferece o flash e qual das câmeras traseiras ele escolhe.

## Diagnóstico no painel (v1.5.1)
- O topo do painel mostra "celular" e "OBS". Se o celular está conectado mas não responde, aparece um aviso amarelo: a página do celular está antiga (feche e abra de novo a aba `/celular` no Chrome do celular).
- "OBS: página antiga?" significa que a fonte do OBS ainda tem o `obs.html` velho: Propriedades da fonte > "Atualizar cache da página atual".
- Sempre que atualizar os arquivos, reinicie o `iniciar.bat`, recarregue a página do celular e atualize o cache da fonte no OBS.

## Versão 1.7: iniciar com o Windows (OBS escondido)
- Abra o OBS uma vez e rode o `instalar-inicio.bat` (duplo clique). Ele descobre onde o OBS está instalado (`obs-caminho.txt`) e cria o atalho "Camera do celular" na pasta Inicializar do Windows.
- Daí em diante, ao ligar o PC sobem sozinhos: o servidor, o Hotkeys (se existir `..\hotkeys`) e o OBS minimizado na bandeja, já com a **Câmera Virtual ligada**. No Discord, Meet e outros, escolha a câmera "OBS Virtual Camera".
- O OBS reabre na última coleção de cenas. Deixe selecionada a cena que mostra só a câmera do celular, porque é ela que a Câmera Virtual envia.
- Para o celular ligar a câmera sozinho, abra uma vez `http://ENDERECO:8765/celular?auto=1` no Chrome do celular (ele lembra). Para desligar esse modo, abra com `?auto=0`. O Chrome precisa ter a permissão de câmera e microfone já concedida para esse endereço.
- **Microfone:** o OBS Virtual Camera leva só o vídeo. O microfone do celular chega ao OBS (gravação e live), mas não aparece como microfone para Discord e Meet. Para isso é preciso um cabo de áudio virtual (por exemplo o VB-Cable) ou usar o microfone do PC nesses programas.
- Para desfazer o início automático: Win+R, `shell:startup`, e apague o atalho "Camera do celular".
- Custo: o OBS aberto escondido usa algumas centenas de MB de RAM e um pouco de CPU o tempo todo.
