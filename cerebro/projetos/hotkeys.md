# Hotkeys (atalhos do PC)

> Tipo: projeto | Criado: 2026-11-30 | Teto: 15 KB

- Status: ativo, versão 1 (30/11/2026). Projeto novo e separado do app da câmera, por decisão dele. [S 2026-11-30]
- O que é: atalhos globais do PC. O primeiro: **Scroll Lock** muta todos os microfones do Windows e, se o app da câmera estiver aberto, muta o microfone do celular e deixa a câmera preta; apertando de novo, volta. [S 2026-11-30]
- Onde: `C:\sofia\vault\hotkeys\` (`hotkeys.py`, `iniciar.bat`, `diagnostico.bat`, `LEIA-ME.md`).
- Por que Scroll Lock: ele quase nunca usa e a tecla já tem sistema de ativado e desativado [S 2026-11-30].
- Aviso na tela: ícone na bandeja (verde, vermelho, amarelo, cinza), etiqueta vermelha fixa no canto superior direito enquanto silenciado e aviso rápido no canto inferior direito [S 2026-11-30].
- Testado por ele no Windows: o diagnóstico listou 5 microfones (High Definition Audio Device e 4 virtuais do Iriun), mutou e restaurou; a tecla, o ícone, a etiqueta e o aviso funcionaram nos prints [O 2026-11-30].
- Ainda falta: ele conferir no mixer do OBS que o microfone para de captar de verdade.
- Sobe com o Windows pelo `inicio-windows.bat` da câmera (se `..\hotkeys\hotkeys.py` existir).
- Limites: o LED do Scroll Lock pode ficar fora de sincronia; jogo em tela cheia exclusiva esconde etiqueta e aviso; programa rodando como administrador pode impedir a leitura da tecla; webcam USB comum não tem como ficar preta por fora.
