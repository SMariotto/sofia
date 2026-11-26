# PROJETAO (Smart Canada 2050): contrato de dados entre módulos e dashboard

Status: decidido com Samuel em 09/10/2026. Falta o grupo confirmar.

## Módulos enviam ao dashboard

1. Energia: carga da bateria (%), tensão da bateria (V), potência solar (W), potência eólica (W), consumo da cidade (W), situação energética (gerando mais, igual ou menos que o consumo).
2. Residencial: temperatura, umidade, aquecimento ligado, presença, persiana aberta ou fechada.
3. Centro Urbano: estado dos postes, estado dos semáforos, vagas livres no estacionamento.
4. Mobilidade: status do terminal, próximo veículo, veículo na plataforma, estado do trem.
5. Economia Circular: umidade do solo (%), nível do reservatório, bomba ligada.

## Dashboard envia comandos aos módulos

- Irrigação: automático ou irrigar agora.
- Iluminação da residência: automático, ligar ou desligar.
- Persiana da casa: abrir ou fechar.
- Demonstração do trem ou do terminal: iniciar ou parar.

## Regras gerais

- Unidades: porcentagem e watts.
- Frequência: cada módulo envia a cada 2 segundos, e na hora quando algo muda.
- Módulo sem resposta: o cartão fica cinza, com "sem sinal" e a hora da última leitura. Os outros dados continuam na tela.

## Formato

Mensagens em JSON. Cada mensagem traz o campo `modulo` e os dados do módulo. Comandos seguem o mesmo formato, com o campo `comando` e o `modulo` de destino.
