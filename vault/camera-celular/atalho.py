# Atalho global da camera do celular (v1).
# Scroll Lock: silencia o microfone E deixa a camera preta; aperta de novo e volta tudo.
# Mostra um icone na bandeja (verde = ao vivo, vermelho = silenciado, cinza = celular desconectado),
# uma etiqueta vermelha fixa no canto da tela enquanto estiver silenciado e um aviso rapido a cada troca.
# Precisa do servidor.py rodando (ele fala com o celular). Uso: iniciar.bat abre os dois.
import asyncio, json, os, queue, sys, threading, time, traceback, webbrowser

TECLA = "scroll lock"          # tecla do atalho
PORTA = 8765
BADGE_FIXO = True              # etiqueta vermelha fixa enquanto silenciado
PASTA = os.path.dirname(os.path.abspath(__file__))
TESTE = "--teste" in sys.argv  # sem tecla/bandeja/tela: le "p" no stdin como se fosse a tecla

def log(*a):
    try:
        with open(os.path.join(PASTA, "atalho.log"), "a", encoding="utf-8") as f:
            f.write(time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a) + "\n")
    except Exception:
        pass
    if TESTE or "--console" in sys.argv:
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

estado = {"celular": False, "mic": True, "cam": True, "ligado": False}
ui = queue.Queue()
loop = None
ws_atual = None
ultimo_cmd = 0.0

def silenciado():
    return (not estado["mic"]) and (not estado["cam"])

def rotulo():
    if not estado["celular"]:
        return "Celular desconectado", "cinza"
    if silenciado():
        return "SILENCIADO: mic mudo e câmera preta", "vermelho"
    partes = []
    if not estado["mic"]:
        partes.append("mic mudo")
    if not estado["cam"]:
        partes.append("câmera preta")
    if partes:
        return "Parcial: " + " e ".join(partes), "amarelo"
    return "Ao vivo: mic e câmera ligados", "verde"

# ---------------- icone da bandeja ----------------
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
            icone.title = "Câmera do celular: " + txt
        except Exception as e:
            log("bandeja:", e)

def iniciar_bandeja():
    global icone
    if pystray is None:
        return
    def abrir(_i=None, _m=None):
        webbrowser.open("http://localhost:%d/painel" % PORTA)
    def alternar_menu(_i=None, _m=None):
        asyncio.run_coroutine_threadsafe(alternar(), loop)
    def sair(_i=None, _m=None):
        _i.stop()
        os._exit(0)
    menu = pystray.Menu(
        pystray.MenuItem("Silenciar / voltar (Scroll Lock)", alternar_menu, default=True),
        pystray.MenuItem("Abrir painel", abrir),
        pystray.MenuItem("Sair", sair))
    icone = pystray.Icon("camcel", desenhar("cinza"), "Câmera do celular", menu)
    icone.run_detached()

# ---------------- avisos na tela (canto) ----------------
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
                            badge["j"] = janela(230, 34, sw - 250, 18, "#c81e32", "● MIC OFF · CÂMERA OFF", 10)
                    elif item[0] == "toast":
                        fechar(toast)
                        cor = {"vermelho": "#c81e32", "verde": "#2ea05a", "amarelo": "#d6a01e", "cinza": "#6e6e76"}[item[2]]
                        toast["j"] = janela(340, 64, sw - 360, sh - 150, cor, item[1], 12)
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

# ---------------- logica ----------------
def mostrar(avisar):
    txt, cor = rotulo()
    atualizar_bandeja()
    ui.put(("badge", BADGE_FIXO and silenciado() and estado["celular"]))
    if avisar:
        ui.put(("toast", txt, cor))
    log("estado:", txt)

aviso_pendente = None

def agendar_aviso():
    # espera as duas respostas (mic e câmera) chegarem antes de avisar, para não piscar "parcial"
    global aviso_pendente
    if aviso_pendente is not None:
        aviso_pendente.cancel()
    aviso_pendente = loop.call_later(0.3, lambda: mostrar(True))

async def enviar(obj):
    if ws_atual is not None and not ws_atual.closed:
        await ws_atual.send_str(json.dumps(obj))

async def alternar():
    global ultimo_cmd
    agora = time.time()
    if agora - ultimo_cmd < 0.35:
        return
    ultimo_cmd = agora
    if not estado["celular"]:
        mostrar(True)
        return
    silenciar = not silenciado()   # se qualquer um dos dois está ligado, silencia os dois
    await enviar({"tipo": "cmd", "acao": "mic", "valor": not silenciar})
    await enviar({"tipo": "cmd", "acao": "cam", "valor": not silenciar})
    log("tecla: silenciar" if silenciar else "tecla: voltar")

async def conectar():
    global ws_atual
    while True:
        try:
            async with aiohttp.ClientSession() as s:
                async with s.ws_connect("ws://localhost:%d/ws?papel=atalho" % PORTA, heartbeat=15) as ws:
                    ws_atual = ws
                    log("conectado ao servidor")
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
                            antes = (estado["mic"], estado["cam"], estado["celular"])
                            estado.update(celular=True, mic=bool(m.get("mic", True)), cam=bool(m.get("cam", True)), ligado=bool(m.get("ligado")))
                            mostrar(False)
                            if (estado["mic"], estado["cam"], True) != antes:
                                agendar_aviso()
        except Exception as e:
            log("servidor indisponível:", e)
        ws_atual = None
        estado["celular"] = False
        mostrar(False)
        await asyncio.sleep(1.5)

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
    # impede abrir dois atalhos ao mesmo tempo (os dois alternariam e se anulariam)
    import socket
    global _trava
    _trava = socket.socket()
    try:
        _trava.bind(("127.0.0.1", PORTA + 1))
        return True
    except OSError:
        return False

async def principal():
    global loop
    if not TESTE and not instancia_unica():
        log("já existe um atalho aberto; saindo")
        return
    loop = asyncio.get_running_loop()
    if TESTE:
        threading.Thread(target=ler_stdin, daemon=True).start()
    else:
        threading.Thread(target=thread_tela, daemon=True).start()
        iniciar_bandeja()
        iniciar_tecla()
    await conectar()

if __name__ == "__main__":
    try:
        asyncio.run(principal())
    except KeyboardInterrupt:
        pass
    except Exception:
        log("erro fatal:", traceback.format_exc())
