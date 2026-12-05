"""Cofre, fase 1: enviar, listar e baixar UM arquivo do canal privado do Telegram.

Segredos ficam FORA de C:\\sofia, em %USERPROFILE%\\.cofre\\config.json:
    {"api_id": 123456, "api_hash": "....", "canal": "nome exato do canal privado"}
Este programa nunca imprime nem grava api_id ou api_hash.
Uso:
    py cofre_fase1.py listar
    py cofre_fase1.py enviar "C:\\caminho\\arquivo.jpg"
    py cofre_fase1.py baixar 123 "C:\\pasta\\destino"
"""
import asyncio
import hashlib
import json
import sys
from pathlib import Path

from telethon import TelegramClient

PASTA = Path.home() / ".cofre"
CONFIG = PASTA / "config.json"
SESSAO = PASTA / "sessao"  # o Telethon cria sessao.session aqui (também é segredo)
LIMITE = int(1.9 * 1024**3)  # abaixo dos 2 GB do Telegram; a fase 2 divide o que passar


def ler_config():
    if not CONFIG.exists():
        sys.exit(f"Não achei {CONFIG}. Crie o arquivo (veja o modelo que a Sofia passou).")
    try:
        c = json.loads(CONFIG.read_text(encoding="utf-8-sig"))
        api_id = int(c["api_id"])
        api_hash = str(c["api_hash"]).strip()
        canal = str(c["canal"]).strip()
    except (ValueError, KeyError, TypeError) as e:
        sys.exit(f"config.json inválido ({type(e).__name__}). Confira os 3 campos: api_id, api_hash, canal.")
    if not api_hash or "COLE_AQUI" in api_hash or not canal or "nome exato" in canal:
        sys.exit("config.json ainda tem texto do modelo. Preencha api_hash e canal.")
    return api_id, api_hash, canal


def sha256(caminho: Path) -> str:
    h = hashlib.sha256()
    with caminho.open("rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


async def achar_canal(client, titulo):
    async for d in client.iter_dialogs():
        if d.title == titulo and (d.is_channel or d.is_group):
            return d.entity
    sys.exit(f'Não achei o canal "{titulo}". Confira o nome exato no config.json.')


def barra(enviado, total):
    pct = 100 * enviado / total if total else 100
    print(f"\r  {pct:5.1f}%  ({enviado/1e6:.1f} de {total/1e6:.1f} MB)", end="", flush=True)


async def listar(client, canal):
    n = 0
    async for m in client.iter_messages(canal, limit=30):
        if m.file:
            print(f"id {m.id:<8} {m.file.size/1e6:9.2f} MB  {m.file.name or '(sem nome)'}")
            n += 1
    if not n:
        print("Nenhum arquivo nas últimas 30 mensagens.")


async def enviar(client, canal, arq):
    p = Path(arq)
    if not p.is_file():
        sys.exit(f"Arquivo não encontrado: {p}")
    if p.stat().st_size > LIMITE:
        sys.exit("Arquivo maior que 1,9 GB. A fase 2 vai dividir; por enquanto use um menor.")
    h = sha256(p)
    print(f"Enviando {p.name} como documento...")
    m = await client.send_file(canal, str(p), force_document=True,
                               caption=f"sha256:{h}", progress_callback=barra)
    print(f"\nPronto. id da mensagem: {m.id}  |  sha256: {h[:16]}...")


async def baixar(client, canal, msg_id, destino):
    m = await client.get_messages(canal, ids=int(msg_id))
    if not m or not m.file:
        sys.exit(f"A mensagem {msg_id} não tem arquivo.")
    pasta = Path(destino)
    pasta.mkdir(parents=True, exist_ok=True)
    print("Baixando...")
    saida = await client.download_media(m, file=str(pasta), progress_callback=barra)
    print(f"\nSalvo em {saida}")
    esperado = (m.message or "").removeprefix("sha256:").strip()
    if esperado:
        ok = sha256(Path(saida)) == esperado
        print("Conferência sha256: " + ("OK, arquivo idêntico." if ok else "DIFERENTE! Não confie neste arquivo."))
    else:
        print("Mensagem sem sha256 para conferir.")


async def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("listar", "enviar", "baixar"):
        sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "enviar" and len(sys.argv) != 3:
        sys.exit('Uso: py cofre_fase1.py enviar "caminho\\arquivo"')
    if cmd == "baixar" and len(sys.argv) != 4:
        sys.exit('Uso: py cofre_fase1.py baixar <id> "pasta\\destino"')
    api_id, api_hash, titulo = ler_config()
    PASTA.mkdir(parents=True, exist_ok=True)
    async with TelegramClient(str(SESSAO), api_id, api_hash) as client:
        # Na primeira vez o Telegram pede telefone e código: você digita no terminal.
        canal = await achar_canal(client, titulo)
        if cmd == "listar":
            await listar(client, canal)
        elif cmd == "enviar":
            await enviar(client, canal, sys.argv[2])
        else:
            await baixar(client, canal, sys.argv[2], sys.argv[3])


if __name__ == "__main__":
    asyncio.run(main())
