# Sofia Video Lab

Ferramenta da Sofia, guardada no cérebro em `C:\sofia\ferramentas\sofia-video-lab\`. Ler quando o Samuel pedir para editar, legendar, analisar, achar graça, pôr som ou deixar mais leve qualquer vídeo ou áudio. Montada a partir de skills e repositórios lidos em 06/12/2026 (ver Fontes). O que veio de terceiros não foi instalado nem testado, vale como ideia até rodar. O que está marcado "testado" rodou de verdade em 06/12/2026.

## 0. O que este ambiente deixa fazer
- A ponte do PC aceita no máximo 400 MB por arquivo e 500 MB por chamada. Arquivo maior: o Samuel corta no PowerShell com `ffmpeg -i IN.mp4 -map 0 -c copy -f segment -segment_time 60 -reset_timestamps 1 pedacos\parte_%02d.mp4` e eu remonto aqui com `concat -c copy`. Testado com um vídeo de 882 MB em 4 pedaços.
- Rede da sessão: PyPI, npm e GitHub passam. Hugging Face e a maioria dos sites não (faster-whisper falhou por isso). Não insistir por outro caminho.
- Sem terminal no PC (sem `device_bash`): o que precisa rodar lá, ele roda no PowerShell e cola só o resultado. O PC dele tem ffmpeg 9.1 completo, instalado em 06/12 com `winget install Gyan.FFmpeg`, e ele inclui o filtro `whisper`.
- Baixar qualquer arquivo, modelo incluído, só com OK dele, dizendo nome, origem e tamanho.
- Entrega ao PC: arquivo pequeno vai direto com `device_commit_files` e `stagedPath`. Arquivo grande: `SendUserFile` devolve um `file_uuid` e o commit usa `fileUuid`. Esperar uns 10 s e conferir o tamanho no disco. O container pode ser regravado (+6 KB aconteceu), então conferir por md5 do vídeo e do áudio decodificados, não pelos bytes.

## 1. Ordem barata, do mais leve ao mais pesado
1. `ffprobe`: duração, codec, resolução, rotação. Vídeo de celular vem vertical com rotação nos metadados.
2. Extrair áudio mono 16 kHz: `ffmpeg -i V -vn -ac 1 -ar 16000 audio.wav`.
3. Mapa de energia: `-af astats=metadata=1:reset=1:length=0.5,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=rms.txt`, resumido por 5 s em script. Nunca colar o arquivo no chat. Num vídeo de fala contínua a energia ficou uniforme e não ajudou, então não depender só dela.
4. Transcrição com tempo (seção 2).
5. Só então olhar imagem: folha de contato de 16 a 18 quadros de 240 px (`-ss T -i V -frames:v 1 -vf scale=240:-2` e `tile=6x3`), depois quadros maiores só dos trechos que importam. Cenas: `select='gt(scene,0.3)'`. Rápido: `-skip_frame nokey`. Teto de 50 a 100 quadros.
6. Nunca ler vídeo ou log inteiro: rodar script, gravar a saída em arquivo, ler o resumo.

## 2. Ouvir e legendar
Eu não ouço áudio. Sem transcrição de verdade, não invento fala nem legenda.
- Aqui, testado: `pip install sherpa-onnx`, modelo `sherpa-onnx-whisper-small.tar.bz2` (639 MB; base 208 MB, tiny 116 MB; todos multilíngues) e `silero_vad.onnx`, dos releases `asr-models` de `github.com/k2-fsa/sherpa-onnx`. O script `transcribe.py` desta pasta faz VAD, transcreve cada trecho em português e imprime `início fim texto`. Rodar com `python3 -I transcribe.py audio.wav saida.json`. Demorou pouco mais de um minuto para 3 min 21 s em 2 núcleos.
- Limites vistos: fala atropelada, vários falantes e ruído geram muito erro (nomes, gíria, palavra inventada). Trecho de VAD longo (mais de uns 15 s) vem sem tempo fino e o aviso de limite de tokens pode cortar o fim; baixar `max_vad` no script ou testar a opção `max_tokens_per_second`. O modelo marca `[risos]`, o que ajuda a achar graça.
- Vários geradores e escolha por frase (testado em 06/12/2026, `transcribe_multi.py`): rodar o mesmo áudio com whisper small (int8 e fp32), base e medium, com VAD curto (`max_speech` 8 s, silêncio 0,2 s), que errou menos que trecho longo. Alinhar por janela de tempo e escolher frase a frase: vale o que mais de um gerador diz igual e o que combina com a cena (camisa do Boca, lanche, nome de amigo). O medium acertou mais, mas inventa frase em trecho com música ou várias vozes; o base só serve de voto e entra em loop repetindo palavra, então descartar a saída repetitiva. Texto que nenhum gerador sustenta fica de fora da legenda, em vez de inventar, e o que escolhi por contexto vai para o Samuel conferir.
- Por isso a legenda sai como rascunho (SRT) e o Samuel corrige antes de dar por pronta.
- Queimar legenda: gerar `.ass` com `PlayResX=1080`, `PlayResY=1920`, fonte DejaVu Sans negrito 58, contorno 6, `MarginV` 320, e usar `ass=legenda.ass` no `-vf`. Para testar um quadro, usar `-copyts -ss T -i` (com `-ss` comum o filtro perde o tempo e não mostra nada).
- Outros caminhos: filtro `whisper` do ffmpeg no PC com modelo ggml baixado por ele (sintaxe não testada, conferir a doc); CapCut com legenda automática.
- Áudio estourado faz o Whisper pular ou inventar: normalizar antes com `loudnorm`.

## 3. Achar o que é engraçado (palpite com prova)
Humor não se mede com um número. Juntar sinais e apresentar como hipótese, sempre com horário:
- Marcas `[risos]` da transcrição, pico de energia depois de pausa, audio tagging (YAMNet ou PANNs, se os pesos forem alcançáveis; sherpa-onnx também traz audio tagging).
- Quadros: expressão exagerada, olhar para a câmera, quebra de expectativa.
- Texto: frase de efeito, pausa antes da palavra final, repetição, exagero.
- Referências só para ler: FunnyNet-W (áudio, imagem e texto juntos), `jrgillick/laughter-detection`, ChuckleNet.
- Quem decide é o Samuel. Perguntar quais momentos foram engraçados e só então gravar o gosto em `samuel/gostos.md` como `[S]`.
- Vídeos de inspiração que ele mandar: analisar ritmo (duração dos cortes, onde entra som, onde entra texto), não copiar o conteúdo.
- Sem áudio ou transcrição, dizer que o julgamento foi só visual.

## 4. Editar (receitas ffmpeg)
- Cortar sem recodificar: `-ss A -to B -c copy` (corta no keyframe). Com precisão: recodificar.
- Versão leve que funcionou (4K vertical 201 s, de 882 MB para 46 MB, imagem quase igual): `-vf scale=1080:-2 -c:v libx265 -preset veryfast -crf 27 -tag:v hvc1 -c:a aac -b:a 128k -movflags +faststart`. Roda a cerca de 0,4x em 2 núcleos (uns 9 min para 3 min 21 s). Avisar o tempo antes e usar `nohup` com log.
- Silêncio e jump cut: `auto-editor` (pip) ou `silencedetect`. Cenas: PySceneDetect.
- Acelerar trecho: `setpts` e `atempo`. Zoom de soco: `crop` com `scale` em expressão no tempo. Vertical 9:16: 1080x1920.
- Legenda queimada: `subtitles=arquivo.srt:force_style='...'`; testar um quadro antes do vídeo inteiro (fonte e tamanho mudam no vertical).
- Volume para redes: `loudnorm=I=-14:TP=-1.5:LRA=11`.
- Legenda animada palavra por palavra: Remotion (`remotion-dev/skills`, regras de captions). Pesado (Node e navegador), só se o simples não bastar.
- Verificar sempre: duração, áudio presente, um quadro comparado ao original, md5 do vídeo decodificado depois da entrega.
- Pedaço de gravação de celular (`_02`) pode vir com HEVC quebrado (falta quadro de referência): quadros viram borrão cinza. Usar o vídeo inteiro, não o pedaço.

## 5. Efeitos sonoros e áudio
- Fontes livres: Freesound (filtro CC0; API com chave dele; o original exige OAuth, a prévia não), Openverse, Pixabay, Kenney (CC0). Registrar fonte, licença e autor de cada som. CC BY pede crédito; CC BY-NC não serve se ele quiser ganhar dinheiro com o vídeo.
- Copiar o estilo, não o arquivo: descrever o som do vídeo de inspiração (tipo, duração, momento) e achar equivalente livre ou sintetizar com ffmpeg (`sine`, `anoisesrc`, envelopes). Não arrancar áudio de vídeo alheio para reaproveitar.
- Embutir: `adelay` para a posição, `amix` com `normalize=0`, `sidechaincompress` para abaixar a música sob a voz.
- Escolher entre sons parecidos: embeddings CLAP, se o modelo for alcançável.
- A lista de sons, com horário e motivo, vai para o Samuel aprovar antes de baixar qualquer coisa.

## 6. Gastar poucos tokens e escolher o modelo
- Este arquivo é a camada curta; detalhe pesado entra só quando a etapa chega.
- Script que grava arquivo e devolve 5 linhas vale mais que comando que despeja tudo.
- Imagens pequenas primeiro, grandes só nos trechos escolhidos.
- Subagentes só para trabalho volumoso e independente (varrer muitos arquivos, extrair quadros, conferir licenças). Cada subagente começa do zero, então tarefa pequena sai mais barata direto.
- Modelo por complexidade da decisão, não por assunto: busca, extração e conferência mecânica no `haiku`; edição e código no `sonnet`; julgamento fino (o que é engraçado, roteiro, decisão final) no modelo mais forte disponível. Os posts lidos dizem que o Haiku custa muitas vezes menos por token, sem número que eu consiga confirmar. Resultado de modelo barato passa por checagem antes de seguir.
- Reportar tempo gasto e espaço em disco, não inventar custo em dinheiro.

## 7. Registro
Uma linha por mensagem na página da conversa, como manda o `ativar.md`. Aprendizado novo de ferramenta vai para `sofia/licoes.md` com data.

## 8. Receitas aprendidas em 06/12/2026
- Baixar vídeo de TikTok para estudar: `winget install --id yt-dlp.yt-dlp --exact` e `yt-dlp -o "%(uploader)s_%(id)s.%(ext)s" <links>`; se falhar, `yt-dlp -U`. Instagram pode pedir login. Baixar pode ferir os termos da plataforma: usar só para estudar ritmo e tipo de som, nunca reaproveitar o arquivo.
- Medir som de corte: cortes pela cena (`select='gt(scene,0.22)'`), RMS de ±0,25 s e centroide espectral. No @criadofilme: som novo e curto (~0,13 s) em 13 de 20 cortes, +6 a +36 dB, médios e agudos.
- Voz lenta e grave (o que ele gosta): trecho a 0,8x com `asetrate=SR*0.8,aresample=SR` no áudio e `setpts=(PTS-STARTPTS)/0.8` na imagem; fade out de 0,3 s no fim e salto de 0,2 a 0,6 s (menor onde a fala continua), depois fade in de 0,12 s. Posição da palavra: estimar pela posição dos caracteres dentro da fala, margem de 0,15 s.
- Montagem sem estourar RAM: um arquivo por trecho (`seg\sNN.mkv`, x264 crf 18, áudio PCM, `-shortest`), concatenar com o demuxer e reencodar uma vez (`-fps_mode cfr`, `aresample=async=1`). Conferir a duração de vídeo e áudio separadas. Script: `montar_efeitos.py`.
- Som sintetizado de transição: ele não gostou. Mandar trecho curto de teste antes.
- Pesquisa de tendência (MediaPipe Hand Landmarker no navegador): ver `projetos/jogo-pintura.md`.

## Fontes lidas (não testadas, salvo as marcadas)
kajisho5/ffmpeg-skill, bradautomates/claude-video, jordanrendric/claude-video-vision, HUANGCHIHHUNGLeo/claude-real-video, affaan-m video-editing, mcp-video (PyPI), remotion-dev/skills, k2-fsa/sherpa-onnx (testado), auto-editor, trsdn/autocut, FunnyNet-W (Holmes-Alan), jrgillick/laughter-detection, YAMNet e PANNs, documentação do Freesound, posts de roteamento de modelos e de divulgação progressiva de skills. Pacotes de terceiros executam código: ler antes de instalar.
