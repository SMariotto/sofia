# Molde Pé de Sapo (editor de camisa e jaqueta)

> Tipo: projeto | Criado: 2026-12-04 (nasceu em 2026-12-02, conversa 007) | Teto: 15 KB

- Status: ativo, versão 5 (publicada em 03/12/2026, 03:05)
- O que é: página-artefato do Claude onde o Samuel e os amigos desenham as camisas e jaquetas do Pé de Sapo FC (frente, costas, 3D), e eu também posso mexer. Não é loja: o objetivo é desenhar e depois procurar onde fabricar. [S 2026-12-02]
- Onde: artefato privado `98f0c5e5-8360-4208-b47a-50eaa749a781`, link https://claude.ai/artifact/KtNewn1RZvUzq13UXk2MBN. Os designs ficam no banco do artefato (4 em 04/12: Titular, Reserva, Camisa III e Camisa III (cópia)). Cópia do código, dos documentos e dos 4 designs em JSON: `C:\sofia\vault\molde-pe-de-sapo\` (a pasta de trabalho da nuvem some em até 30 dias).
- Identidade [S 2026-12-02]: verde `#184722` e `#1e572a`, ouro `#c9a302` e `#b39101`, creme `#e3d391`; escudo verde, branco e preto com o sapo e "PDS DESDE 2026". Ele quer releitura no estilo do vídeo de referência (editor vetorial 2D) mantendo essa identidade.
- Regras: a Sofia não aparece em nada do editor nem do que for para o grupo [S 2026-11-27]; sem logos de marcas nem escudos de outros clubes (decisão minha, não perguntei) [O 2026-12-02]; nunca apagar nem sobrescrever os designs salvos dele sem OK.

## Feito
- v1 e v2 (02/12): camisa de frente e costas, listras, faixa, metades, cores, gola, escudo, nome e número, 8 tecidos, 12 estampas, 8 estilos prontos, desfazer e refazer, PNG e SVG. Titular (verde e ouro) e Reserva (creme com faixa verde) dele convertidas.
- v3 e v4 (02/12): aba 3D com manequim de vitrine, manequim invisível e cabide; tecido com brilho e trama, costuras, sombras, vento; salvamento por fila (sem perder edição) e proteção contra código malicioso vindo do banco. 3 rodadas de revisão, 7 agentes.
- v5 (03/12): 14 recursos novos (tom sobre tom, 4 golas novas, frisos, selo, faixa e V no peito, quartos, raglan, painéis, filetes, desvanecer, número vazado, placa atrás do nome, frase na nuca), Coleção de 24 modelos (9 inspirados em clássicos só em palavras, 15 originais do Pé de Sapo) que copia para a lista só quando ele clica, golas e polo em 3D, estampa sem esticar nas laterais. Revisão r5: nenhuma regressão e uma falha de segurança (`__proto__`) corrigida.
- Documentos que mandei a ele: `guia-design-pe-de-sapo.md`, `registro-mega-atualizacao-molde.md`, folha `colecao-pe-de-sapo-24-modelos.png`.

## Pendências conhecidas [O 2026-12-03]
- 3D: a gola em tubo afunda na costura do ombro; no manequim a gola padre inclina para trás; os ilhoses do cadarço ficam um pouco fora da fenda.
- 2D: a frase da nuca some sobre listra da mesma cor e o editor não avisa.
- A jaqueta ainda não foi desenhada: só depois de ele aprovar a camisa.
- Acesso dos amigos: o artefato é privado; para eles mexerem precisam de conta com permissão de edição. Ele pode escolher uma miniatura pelo menu Compartilhar. Não discuti isso com ele ainda.
- Testei no Chrome da nuvem, não no Brave dele.
- A Camisa III (creme com filetes pretos, nome FELIPE, número 19, "2025 ©") e a cópia foram criadas em 03/12 entre 16:54 e 17:21; não sei quem criou. Os 4 designs estão em JSON em `vault\molde-pe-de-sapo\designs\` (retrato de 04/12, 01:05; salvo de novo quando ele pedir).

## Próximo passo
Ele abrir a v5, dizer o que aprovou e o que quer mudar; aí a jaqueta.
## Versão web (11/12/2026, conversa 013)
- No ar: https://molde-pds.vercel.app (conta Vercel dele, Hobby, projeto molde-pds). Código: repo privado `SMariotto/molde-pds`; cópia de trabalho em `vault\molde-pe-de-sapo-web\` e a pasta do repo em `C:\molde-pds` (fora do C:\sofia, para não aninhar repositórios). Para publicar: o `index.html` vai para lá e ele roda `git add`, `git commit`, `git push`; a Vercel publica sozinha. Eu não consigo dar push daqui.
- Banco: Supabase, org `pds`, projeto `molde-pds` (São Paulo). A página usa só a chave pública (publishable); nenhuma chave secreta em lugar nenhum. As regras ficam no servidor (funções `salvar_camisa`, `apagar_camisa`, `verificar_codigo`): modelos oficiais só leitura; apagar só marca como apagado e guarda a versão no histórico; apagar e editar oficial exige o código do dono (3 cliques em Excluir modelo); 5 camisas novas a cada 30 min no total; cada pessoa só edita o que criou; 5 códigos errados travam 15 min. O código ele cadastrou e trocou sozinho; nunca guardei.
- Oficiais agora (backup de 11/12, 23:08): Felipe, Original, Matheus, Samuel. Os antigos (Titular, Reserva, Camisa III e cópia) seguem em `vault\molde-pe-de-sapo\designs\`. Backups dele em `C:\Users\Samuel\Pictures\camisas-pds\`.
- Editor novo: seção "Ordem das camadas" (12 camadas, setas; padrão igual ao antigo) e botões "Baixar todos os modelos" e "Restaurar de um backup".
- Limites: o plano grátis do Supabase pausa o projeto após cerca de 1 semana sem uso e não tem backup automático. Testei no navegador automático, não no Brave dele.
- Pendente: escudo, texto e número ainda são uma camada só; modelos que ele criou no navegador antes não estão no banco (subir com Restaurar, conta no limite de 5); quem dos amigos pode criar camisas não foi discutido.
