# PROJETAO: prompt da camada 3 da planta (sensores e ESP32)

Entregue na sessão 021 (09/10/2026). Colar no mesmo chat do Claude Design, com a camada 2 aberta. A versão atualizada da planta fica em `vault\documentos\escola\projetao\Planta baixa escolar técnica.zip`.

```
Use a camada 2 como base. Mantenha tudo como está, exceto o que está indicado abaixo.

Ajuste: a estação de trem e o ponto de ônibus devem ter contorno sólido, sem tracejado.

Nesta camada, adicione só os sensores (S) e as placas ESP32 (E), em vista de cima, com as posições em centímetros a partir do canto superior esquerdo da palete. Cada item é um quadrado ou retângulo pequeno, com rótulo curto (S1, E1 etc.). Escala: 1 cm = 6 px.

Legenda no rodapé, em 5 linhas: uma linha por ESP32 com o módulo que ele controla, e uma linha para os sensores.

Bloco 1, Energia Renovável:
- E1 (ESP32), 3 x 2 cm, em (6, 6).
- S1, sensor de tensão e corrente, 2 x 2 cm, em cima da caixa de bateria, (7, 29).
- S2, sensor de luz (LDR), 1 x 1 cm, entre as duas placas solares, em (12, 19).

Bloco 3, Centro Urbano:
- E2 (ESP32), 3 x 2 cm, em (66, 6).
- S3, sensor de luz (LDR), 1 x 1 cm, em (46, 7).
- S4, S5, S6, S7, sensores de vaga, 2 x 2 cm cada, no centro de cada vaga: (52, 23), (64, 23), (52, 29), (64, 29).
- S8 e S9, sensores de veículo na avenida, 2 x 2 cm, em (40, 40) e (60, 40).

Bloco 5, Economia Circular:
- E3 (ESP32), 3 x 2 cm, em (110, 6).
- S10, sensor de umidade do solo, 1 x 1 cm, no canteiro do meio, em (97, 23).
- S11, sensor de nível, 1 x 2 cm, dentro do reservatório, em (97, 15).
- P1, bomba d'água, 2 x 2 cm, em (91, 27).

Bloco 2, Área Residencial:
- E4 (ESP32), 3 x 2 cm, em (6, 49).
- S12, sensor de luz (LDR), 1 x 1 cm, na frente do bloco, em (10, 93).
- S13, sensor de presença (PIR), 2 x 2 cm, na frente do bloco, em (40, 93).
- S14, sensor de temperatura e umidade (DHT22), 2 x 2 cm, dentro da casa 1, em (14, 64).
- S15, servo da persiana, 2 x 1 cm, na parede lateral da casa 2, em (32, 61).

Bloco 4, Mobilidade:
- E5 (ESP32), 3 x 2 cm, em (112, 50).
- S16, sensor de aproximação do ônibus, 1 x 2 cm, na entrada do ponto, em (60, 76).
- P2, painel de partidas, 3 x 2 cm, dentro do ponto, em (76, 73).
- S17 e S18, sensores de fim de curso do trem, 1 x 2 cm cada, nas duas pontas do trilho: (60, 59) e (110, 59).

Tudo em português.
```

Em aberto: os sensores da fileira de cima (S2, S3, S10, S11) ficam longe do visitante. Proposta, ainda não decidida: cabo de 1 m com a ponta na frente da mesa.
