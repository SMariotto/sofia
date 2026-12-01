# Servidor da Camera do Celular (v1.3: painel de controle no PC). Serve as paginas e repassa mensagens entre o celular e o OBS.
# Uso: py servidor.py   (ou iniciar.bat). Precisa de: py -m pip install aiohttp psutil
import json, os, shutil, socket, subprocess
from aiohttp import web, WSMsgType
try:
    import psutil
    psutil.cpu_percent(None)
except Exception:
    psutil = None

PORTA = 8765
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
clientes = {}  # ws -> papel ("celular", "obs" ou "painel")
ARQ_FILTRO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "filtro.json")
FILTRO = {"ligado": True, "suavizar": 0.0, "ruido": 0.0, "brilho": 0.0, "contraste": 0.0, "saturacao": 0.0, "nitidez": 0.0}
try:
    with open(ARQ_FILTRO, encoding="utf-8") as f:
        for k, v in json.load(f).items():
            if k in FILTRO:
                FILTRO[k] = v
except Exception:
    pass


def salvar_filtro():
    try:
        with open(ARQ_FILTRO, "w", encoding="utf-8") as f:
            json.dump(FILTRO, f)
    except Exception:
        pass


async def enviar_outros(origem, dados):
    texto = json.dumps(dados)
    for ws in list(clientes):
        if ws is not origem and not ws.closed:
            try:
                await ws.send_str(texto)
            except Exception:
                pass


async def ws_handler(request):
    ws = web.WebSocketResponse(heartbeat=15)
    await ws.prepare(request)
    papel = request.query.get("papel", "?")
    clientes[ws] = papel
    await ws.send_json({"tipo": "filtro-estado", "valores": FILTRO})
    await ws.send_json({"tipo": "presentes", "papeis": [p for c, p in clientes.items() if c is not ws]})
    await enviar_outros(ws, {"tipo": "entrou", "papel": papel})
    try:
        async for msg in ws:
            if msg.type == WSMsgType.TEXT:
                try:
                    dados = json.loads(msg.data)
                except ValueError:
                    continue
                if dados.get("tipo") == "filtro" and isinstance(dados.get("valores"), dict):
                    for k, v in dados["valores"].items():
                        if k == "ligado":
                            FILTRO[k] = bool(v)
                        elif k in FILTRO and isinstance(v, (int, float)):
                            FILTRO[k] = float(v)
                    salvar_filtro()
                    dados = {"tipo": "filtro-estado", "valores": FILTRO}
                    await ws.send_str(json.dumps(dados))
                await enviar_outros(ws, dados)
    finally:
        clientes.pop(ws, None)
        await enviar_outros(None, {"tipo": "saiu", "papel": papel})
    return ws


async def stats(request):
    if psutil is None:
        return web.json_response({"ok": False})
    vm = psutil.virtual_memory()
    try:
        disco = psutil.disk_usage(os.path.abspath(os.sep)).percent
    except Exception:
        disco = None
    return web.json_response({
        "ok": True,
        "cpu": round(psutil.cpu_percent(None)),
        "ram": round(vm.percent),
        "ram_usada_gb": round(vm.used / 2**30, 1),
        "ram_total_gb": round(vm.total / 2**30, 1),
        "disco": disco,
    })


@web.middleware
async def sem_cache(request, handler):
    resp = await handler(request)
    resp.headers["Cache-Control"] = "no-store"
    return resp


async def pagina(nome):
    async def h(request):
        return web.FileResponse(os.path.join(PASTA, nome))
    return h


def ips_locais():
    achados = set()
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127."):
                achados.add(ip)
    except Exception:
        pass
    return sorted(achados)


def tentar_adb():
    adb = shutil.which("adb")
    if not adb:
        return False
    try:
        r = subprocess.run([adb, "reverse", "tcp:%d" % PORTA, "tcp:%d" % PORTA], capture_output=True, text=True, timeout=8)
        return r.returncode == 0
    except Exception:
        return False


async def main():
    app = web.Application(middlewares=[sem_cache])
    app.router.add_get("/ws", ws_handler)
    app.router.add_get("/celular", await pagina("celular.html"))
    app.router.add_get("/stats", stats)
    app.router.add_get("/painel", await pagina("painel.html"))
    app.router.add_get("/obs", await pagina("obs.html"))
    app.router.add_get("/", await pagina("celular.html"))
    app.router.add_get("/favicon.ico", lambda r: web.Response(status=204))
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", PORTA).start()
    print("Camera do Celular rodando na porta %d" % PORTA)
    print("OBS (fonte Navegador):  http://localhost:%d/obs" % PORTA)
    print("Painel no PC (navegador): http://localhost:%d/painel" % PORTA)
    for ip in ips_locais():
        print("Celular:                http://%s:%d/celular" % (ip, PORTA))
    if tentar_adb():
        print("adb reverse ok: no celular tambem funciona  http://localhost:%d/celular" % PORTA)
    else:
        print("(adb nao encontrado ou celular sem depuracao USB: use o endereco com IP acima)")
    if psutil is None:
        print("(painel do PC desligado: rode  py -m pip install psutil )")
    print("Feche esta janela para parar.")
    import asyncio
    await asyncio.Event().wait()


if __name__ == "__main__":
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
