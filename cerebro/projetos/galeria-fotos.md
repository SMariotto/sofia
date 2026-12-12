# Galeria de fotos (site com login)

> Tipo: projeto | Criado: 2026-12-11 | Teto: 15 KB

- Status: só ideia, nada feito. Fica para a semana que vem, depois do limite semanal reiniciar (domingo à noite, 13/12). [S 2026-12-11]
- O que é: site onde ficam guardadas as fotos dele, com login e senha, upload e download. [S 2026-12-11]
- Desenho que combinei: Supabase para login e registro das fotos (já temos conta e org `pds`), Cloudflare R2 ou Backblaze B2 para os arquivos (10 GB grátis cada); somar bancos é possível, o site registra em qual está cada foto. GitHub não serve (bloqueia arquivo acima de 100 MiB). [O 2026-12-11]
- Antes de escrever código, verificar: (1) R2 e B2 pedem cartão ou idade mínima (ele tem 15, talvez precise de adulto); (2) o projeto grátis do Supabase pausa por inatividade; (3) tentar abrir foto sem login para ver se a segurança segura. [O 2026-12-11]
- Regras: fotos também em outro lugar (não como única cópia); chaves nunca no repositório nem no chat; nada se apaga sem OK. Os vídeos grandes seguem para o notebook da avó, separados da galeria.
