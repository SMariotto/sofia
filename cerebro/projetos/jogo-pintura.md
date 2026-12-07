# SofiaBrush (jogo de pintura com as mãos)
> Tipo: projeto | Criado: 2026-12-06 | Teto: 15 KB
- Status: ativo (teste de viabilidade)
- O que é: jogo de pintura para PC inspirado no Painting VR, jogado com as mãos na câmera do PC ou do celular, como um "Kinect". [S 2026-12-06]
- Onde: `C:\sofia\vault\jogo-pintura\` (`index.html`, `iniciar.bat`, `LEIA-ME.md`)
- Decisões: primeira versão é só o teste de 30 minutos; destino é só ele e amigos; usa as duas câmeras (webcam e celular). Nome, arte e código próprios, sem copiar o Painting VR (jogo pago da Oisoi Studio). [S 2026-12-06][D 2026-12-06]
- Limite técnico: câmera comum não dá profundidade exata, então a mão move o pincel no plano da tela e a pinça (polegar + indicador) decide quando pintar; não existe "tocar" a tela como na VR. [O 2026-12-06]
- Feito: página `index.html` com MediaPipe Hand Landmarker (modelo e biblioteca baixados da internet na hora), seletor de câmera, pinça com histerese, filtro de suavização, paleta, desfazer, até 2 mãos e botão "Relatório" com FPS, perdas de rastreio, tremida e pinças falhas. Sintaxe conferida, mas não testada com câmera. [O 2026-12-06]
- PC dele: Ryzen 7 5700G sem placa de vídeo dedicada e 16 GB de RAM; estúdio 3D realista vai pesar, quadro 2D deve rodar. [O 2026-12-06]
- Medições dele (Iriun, 06/12): GPU 6 fps e 154 ms (ruim); CPU 640x480 com 2 mãos 16 fps e 57 a 63 ms; CPU 640x480 com 1 mão 34 fps e 28 ms, mão em 95 a 98% dos quadros. Padrão: CPU, 640x480, 1 mão. Pinça com 2 quadros para ligar e 3 para desligar; tolerância de 0,12 s de perda. [S 2026-12-06][O 2026-12-06]
- Nome: SofiaBrush. [S 2026-12-06]
- Decisão dele: sem pinça; quer ver um pincel na mão e usá-lo como na VR. Teste 2 (`index.html`): pincel no indicador, "encostar" empurrando a mão (profundidade pelo tamanho da mão), pressão, potes com mistura, tinta que acaba, 4 pincéis. O teste da pinça ficou em `teste-pinca.html`. [S 2026-12-06][O 2026-12-06]
- Risco principal: a profundidade vem só do tamanho da mão e pode ser ruidosa; o relatório do teste 2 mede o ruído.
- Próximo passo: ele roda o teste 2, pinta uns 2 minutos e cola o "Relatório".
