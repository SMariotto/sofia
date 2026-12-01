# Hotkeys (v1). Scroll Lock = silenciar TUDO: muta todos os microfones do Windows e, se o app da
# câmera do celular estiver conectado, muta o microfone dele e deixa a câmera preta. Aperta de novo e volta.
# Aviso: ícone na bandeja (verde ao vivo / vermelho silenciado / amarelo parcial / cinza sem microfone),
# etiqueta vermelha fixa no canto da tela enquanto estiver silenciado e um aviso rápido a cada troca.
# Uso: iniciar.bat   |   py hotkeys.py --diagnostico  (lista os microfones e testa o mute)
import asyncio, json, os, queue, sys, threading, time, traceback, webbrowser

TECLA = "scroll lock"          # tecla do atalho
PORTA_CAMERA = 8765            # servidor do app da câmera do celular (opcional)
BADGE_FIXO = True              # etiqueta vermelha fixa enquanto silenciado
PASTA = os.path.dirname(os.path.abspath(__file__))
TESTE = "--teste" in sys.argv          # simulação sem Windows: lê "p" no stdin como se fosse a tecla
DIAG = "--diagnostico" in sys.argv

def log(*a):
    try:
        with open(os.path.join(PASTA, "hotkeys.log"), "a", encoding="utf-8") as f:
            f.write(time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a) + "\n")
    except Exception:
        pass
    if TESTE or DIAG or "--console" in sys.argv:
        print(*a, flush=True)

keyboard = pystray = Image = ImageDraw = tk = None
if not TESTE:
    try:
        import keyboard
    except Exception as e:
        log("sem 'keyboard':", e)
    try:
        import pystray
        from PIL import Image, ImageDraw
    except Exception as e:
        log("sem 'pystray/Pillow':", e)
    try:
        import tkinter as tk
    except Exception as e:
        log("sem tkinter:", e)
import aiohttp
from concurrent.futures import ThreadPoolExecutor

# ---------------- microfones do Windows (Core Audio, via pycaw) ----------------
class MicsWindows:
    """Todas as chamadas COM ficam numa única thread, que inicializa o COM uma vez."""
    def __init__(self):
        self.ex = ThreadPoolExecutor(max_workers=1, initializer=self._init)
        self.erro_logado = False

    @staticmethod
    def _init():
        import comtypes
        comtypes.CoInitialize()

    @staticmethod
    def _dispositivos():
        from pycaw.pycaw import AudioUtilities
        from pycaw.constants import EDataFlow, DEVICE_STATE
        return AudioUtilities.GetAllDevices(data_flow=EDataFlow.eCapture.value, device_state=DEVICE_STATE.ACTIVE.value)

    def _listar(self):
        res = []
        for d in self._dispositivos():
            try:
                res.append((d.id, d.FriendlyName or d.id, bool(d.EndpointVolume.GetMute())))
            except Exception as e:
                log("mic ignorado:", getattr(d, "id", "?"), e)
        return res

    def _definir(self, mapa):
        feitos = 0
        for d in self._dispositivos():
            if d.id in mapa:
                try:
                    d.EndpointVolume.SetMute(1 if mapa[d.id] else 0, None)
                    feitos += 1
                except Exception as e:
                    log("não consegui mudar o mute de", d.FriendlyName, e)
        return feitos

    async def listar(self):
        try:
            return await asyncio.get_running_loop().run_in_executor(self.ex, self._listar)
        except Exception as e:
            if not self.erro_logado:
                log("erro ao listar microfones:", traceback.format_exc())
                self.erro_logado = True
            return None

    async def definir(self, mapa):
        try:
            return await asyncio.get_running_loop().run_in_executor(self.ex, self._definir, mapa)
        except Exception:
            log("erro ao mudar mute:", traceback.format_exc())
            return 0

class MicsFalso:
    """Só para o modo --teste (Linux)."""
    def __init__(self):
        self.d = {"mic-usb": ["Microfone USB", False], "mic-fone": ["Fone", False], "mic-mudo": ["Mic que já estava mudo", True]}
    async def listar(self):
        return [(k, v[0], v[1]) for k, v in self.d.items()]
    async def definir(self, mapa):
        for k, m in mapa.items():
            if k in self.d:
                self.d[k][1] = bool(m)
        return len(mapa)

mics = MicsFalso() if TESTE else MicsWindows()

# ---------------- estado ----------------
estado = {"celular": False, "pmic": True, "pcam": True}   # celular = app da câmera conectado
win = {"lista": None}                                      # [(id, nome, mutado)] ou None se deu erro
lembrar = set()                                            # microfones que estavam ligados antes de silenciar
ui = queue.Queue()
loop = None
ws_atual = None
ultimo = 0.0

def algo_ligado():
    if win["lista"]:
        if any(not m for _, _, m in win["lista"]):
            return True
    if estado["celular"] and (estado["pmic"] or estado["pcam"]):
        return True
    return False

def rotulo():
    lista = win["lista"] or []
    cel = estado["celular"]
    if not lista and not cel:
        return "Nenhum microfone encontrado", "cinza"
    vivo_win = sum(1 for _, _, m in lista if not m)
    mudo_win = len(lista) - vivo_win
    vivo_cel = cel and (estado["pmic"] or estado["pcam"])
    mudo_cel = cel and (not estado["pmic"] or not estado["pcam"])
    if vivo_win == 0 and not vivo_cel:
        return "SILENCIADO: microfones mudos e câmera preta", "vermelho"
    # microfones que você deixa mudos por conta própria não contam como "parcial": só avisa se TODOS
    # os do Windows estão mudos com o celular ligado, ou se o celular está só meio silenciado
    if (lista and vivo_win == 0) or mudo_cel:
        return "Parcial: ainda tem algo ligado", "amarelo"
    return "Ao vivo", "verde"

def detalhe():
    lista = win["lista"] or []
    t = "%d mic(s) Windows, %d mudo(s). Celular: %s" % (len(lista), sum(1 for _, _, m in lista if m), "conectado" if estado["celular"] else "desconectado")
    return t

# ---------------- ícone da bandeja ----------------
CORES = {"verde": (46, 160, 90), "vermelho": (200, 30, 50), "cinza": (110, 110, 118), "amarelo": (214, 160, 30)}
icone = None

def desenhar(cor):
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((2, 2, 62, 62), fill=CORES[cor])
    d.rounded_rectangle((25, 12, 39, 36), radius=7, fill="white")
    d.arc((19, 22, 45, 46), 0, 180, fill="white", width=3)
    d.line((32, 46, 32, 52), fill="white", width=3)
    d.line((25, 53, 39, 53), fill="white", width=3)
    if cor == "vermelho":
        d.line((12, 12, 52, 52), fill=(255, 255, 255), width=6)
    return img

def atualizar_bandeja():
    txt, cor = rotulo()
    if icone is not None:
        try:
            icone.icon = desenhar(cor)
            icone.title = ("Hotkeys: " + txt + "\n" + detalhe())[:127]
        except Exception as e:
            log("bandeja:", e)

def iniciar_bandeja():
    global icone
    if pystray is None:
        return
    def alternar_menu(_i=None, _m=None):
        asyncio.run_coroutine_threadsafe(alternar(), loop)
    def abrir_painel(_i=None, _m=None):
        webbrowser.open("http://localhost:%d/painel" % PORTA_CAMERA)
    def sair(_i=None, _m=None):
        _i.stop()
        os._exit(0)
    menu = pystray.Menu(
        pystray.MenuItem("Silenciar / voltar (Scroll Lock)", alternar_menu, default=True),
        pystray.MenuItem("Abrir painel da câmera", abrir_painel),
        pystray.MenuItem("Sair", sair))
    icone = pystray.Icon("hotkeys", desenhar("cinza"), "Hotkeys", menu)
    icone.run_detached()

# ---------------- avisos no canto da tela ----------------
def thread_tela():
    if tk is None:
        return
    try:
        root = tk.Tk()
        root.withdraw()
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()

        def janela(w, h, x, y, cor, texto, tam):
            j = tk.Toplevel(root)
            j.overrideredirect(True)
            j.attributes("-topmost", True)
            try:
                j.attributes("-alpha", 0.93)
            except Exception:
                pass
            j.configure(bg=cor)
            j.geometry("%dx%d+%d+%d" % (w, h, x, y))
            tk.Label(j, text=texto, fg="white", bg=cor, font=("Segoe UI", tam, "bold")).pack(expand=True, fill="both")
            return j

        badge = {"j": None}
        toast = {"j": None, "t": 0}

        def fechar(j):
            try:
                j["j"].destroy()
            except Exception:
                pass
            j["j"] = None

        def poll():
            try:
                while True:
                    item = ui.get_nowait()
                    if item[0] == "badge":
                        fechar(badge)
                        if item[1]:
                            badge["j"] = janela(250, 34, sw - 270, 18, "#c81e32", "● SILENCIADO · MIC E CÂMERA OFF", 10)
                    elif item[0] == "toast":
                        fechar(toast)
                        cor = {"vermelho": "#c81e32", "verde": "#2ea05a", "amarelo": "#d6a01e", "cinza": "#6e6e76"}[item[2]]
                        toast["j"] = janela(380, 64, sw - 400, sh - 150, cor, item[1], 12)
                        toast["t"] = time.time() + 1.8
            except queue.Empty:
                pass
            if toast["j"] is not None and time.time() > toast["t"]:
                fechar(toast)
            root.after(80, poll)

        poll()
        root.mainloop()
    except Exception:
        log("tela:", traceback.format_exc())

# ---------------- lógica ----------------
def mostrar(avisar):
    txt, cor = rotulo()
    atualizar_bandeja()
    ui.put(("badge", BADGE_FIXO and cor == "vermelho"))
    if avisar:
        ui.put(("toast", txt, cor))
    log("estado:", txt, "|", detalhe())

aviso_pendente = None

def agendar_aviso():
    global aviso_pendente
    if aviso_pendente is not None:
        aviso_pendente.cancel()
    aviso_pendente = loop.call_later(0.4, lambda: mostrar(True))

async def enviar(obj):
    if ws_atual is not None and not ws_atual.closed:
        await ws_atual.send_str(json.dumps(obj))

async def atualizar_windows():
    lista = await mics.listar()
    if lista is not None:
        win["lista"] = lista
    return lista

async def alternar():
    global ultimo
    agora = time.time()
    if agora - ultimo < 0.35:
        return
    ultimo = agora
    lista = await atualizar_windows()
    if lista is None:
        ui.put(("toast", "Não consegui ler os microfones do Windows (veja hotkeys.log)", "amarelo"))
        return
    if algo_ligado():
        # SILENCIAR: lembra quais microfones estavam ligados e muta todos
        lembrar.clear()
        lembrar.update(i for i, _, m in lista if not m)
        await mics.definir({i: True for i, _, _ in lista})
        if estado["celular"]:
            await enviar({"tipo": "cmd", "acao": "mic", "valor": False})
            await enviar({"tipo": "cmd", "acao": "cam", "valor": False})
        log("tecla: silenciar; lembrando", len(lembrar), "mic(s)")
    else:
        # VOLTAR: desmuta só os que estavam ligados antes (ou todos, se não lembra de nenhum)
        alvo = set(lembrar) if lembrar else {i for i, _, _ in lista}
        await mics.definir({i: False for i in alvo})
        if estado["celular"]:
            await enviar({"tipo": "cmd", "acao": "mic", "valor": True})
            await enviar({"tipo": "cmd", "acao": "cam", "valor": True})
        log("tecla: voltar; desmutando", len(alvo), "mic(s)")
    await asyncio.sleep(0.25)
    await atualizar_windows()
    agendar_aviso()

async def vigiar_windows():
    """Relê os microfones a cada 2 s: pega mudanças feitas por fora (Windows, outros programas)."""
    while True:
        antes = win["lista"]
        await atualizar_windows()
        if antes != win["lista"]:
            mostrar(False)
        await asyncio.sleep(2)

async def conectar_celular():
    global ws_atual
    falhas = 0
    while True:
        try:
            async with aiohttp.ClientSession() as s:
                async with s.ws_connect("ws://localhost:%d/ws?papel=atalho" % PORTA_CAMERA, heartbeat=15) as ws:
                    ws_atual = ws
                    falhas = 0
                    log("conectado ao servidor da câmera")
                    await enviar({"tipo": "pedir-estado"})
                    async for msg in ws:
                        if msg.type != aiohttp.WSMsgType.TEXT:
                            continue
                        try:
                            m = json.loads(msg.data)
                        except ValueError:
                            continue
                        t = m.get("tipo")
                        if t == "presentes":
                            estado["celular"] = "celular" in m.get("papeis", [])
                            mostrar(False)
                            await enviar({"tipo": "pedir-estado"})
                        elif t == "entrou" and m.get("papel") == "celular":
                            estado["celular"] = True
                            mostrar(False)
                            await enviar({"tipo": "pedir-estado"})
                        elif t == "saiu" and m.get("papel") == "celular":
                            estado["celular"] = False
                            mostrar(False)
                        elif t == "estado":
                            estado.update(celular=True, pmic=bool(m.get("mic", True)), pcam=bool(m.get("cam", True)))
                            mostrar(False)
        except Exception as e:
            falhas += 1
            if falhas in (1, 30) or falhas % 300 == 0:
                log("servidor da câmera indisponível (ok se você não estiver usando o app):", e)
        ws_atual = None
        if estado["celular"]:
            estado["celular"] = False
            mostrar(False)
        await asyncio.sleep(2)

def ler_stdin():
    for linha in sys.stdin:
        if linha.strip() == "p":
            asyncio.run_coroutine_threadsafe(alternar(), loop)

def iniciar_tecla():
    if keyboard is None:
        log("atalho de teclado indisponível (instale: py -m pip install keyboard)")
        return
    apertada = {"v": False}
    def baixo(_e):
        if not apertada["v"]:
            apertada["v"] = True
            asyncio.run_coroutine_threadsafe(alternar(), loop)
    def cima(_e):
        apertada["v"] = False
    keyboard.on_press_key(TECLA, baixo)
    keyboard.on_release_key(TECLA, cima)
    log("atalho ativo:", TECLA)

def instancia_unica():
    import socket
    global _trava
    _trava = socket.socket()
    try:
        _trava.bind(("127.0.0.1", 8799))
        return True
    except OSError:
        return False

async def diagnostico():
    print("Microfones ativos do Windows:")
    lista = await mics.listar()
    if lista is None:
        print("  ERRO: não consegui listar. Veja hotkeys.log")
        return
    if not lista:
        print("  (nenhum microfone ativo encontrado)")
    for i, n, m in lista:
        print("  -", n, "| mutado:", m)
    if lista:
        print("Testando: mutando todos por 3 segundos e voltando ao que estava...")
        antes = {i: m for i, _, m in lista}
        await mics.definir({i: True for i in antes})
        await asyncio.sleep(1)
        print("  depois de mutar:", [(n, m) for _, n, m in (await mics.listar() or [])])
        await asyncio.sleep(2)
        await mics.definir(antes)
        print("  restaurado:", [(n, m) for _, n, m in (await mics.listar() or [])])
    print("Pronto.")

async def principal():
    global loop
    loop = asyncio.get_running_loop()
    if DIAG:
        await diagnostico()
        return
    if not TESTE and not instancia_unica():
        log("já existe um Hotkeys aberto; saindo")
        return
    if TESTE:
        threading.Thread(target=ler_stdin, daemon=True).start()
    else:
        threading.Thread(target=thread_tela, daemon=True).start()
        iniciar_bandeja()
        iniciar_tecla()
    await atualizar_windows()
    mostrar(False)
    await asyncio.gather(vigiar_windows(), conectar_celular())

if __name__ == "__main__":
    try:
        asyncio.run(principal())
    except KeyboardInterrupt:
        pass
    except Exception:
        log("erro fatal:", traceback.format_exc())
