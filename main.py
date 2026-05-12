"""
J.A.R.V.I.S. - Demo macOS
Flujo: palmada → boot UI → saludo + clima → YouTube → tareas del día
"""

import asyncio
import json
import os
import subprocess
import threading
import time
import webbrowser
import urllib.request
from pathlib import Path

import numpy as np
import pyaudio
import edge_tts
import tempfile

try:
    from aiohttp import web
    AIOHTTP_OK = True
except ImportError:
    AIOHTTP_OK = False

# ── Configuración ──────────────────────────────────────────────────────────
TASKS_FILE    = Path(__file__).parent / "tasks.txt"
YOUTUBE_URL   = "https://youtu.be/qRrElw4TSB4?si=WVPYVhpmWpkeyQmB"
USER_NAME     = "NapsterDev"
CITY          = "Lima"
PORT          = 8765
UI_PATH       = Path(__file__).parent / "ui" / "index.html"

# Detección de palmadas
CLAP_THRESHOLD = 550
CLAP_COOLDOWN  = 0.3
CLAP_WINDOW    = 1.5
SAMPLE_RATE    = 44100
CHUNK          = 1024

# Voz
VOICE          = "es-MX-JorgeNeural"
VOICE_RATE     = "+30%"

# ── Estado global ───────────────────────────────────────────────────────────
state = {
    "state": "idle",
    "message": "",
    "query": "",
    "tasks": [],
    "weather": {}
}


# ═══════════════════════════════════════════════════════════════════════════
# SERVIDOR HTTP
# ═══════════════════════════════════════════════════════════════════════════

async def handle_state(request):
    if not AIOHTTP_OK:
        return
    return web.Response(
        text=json.dumps(state, ensure_ascii=False),
        content_type="application/json",
        headers={"Access-Control-Allow-Origin": "*"}
    )

async def start_server():
    if not AIOHTTP_OK:
        print("[SERVER] aiohttp no instalado. UI sin polling de estado.")
        return
    app = web.Application()
    app.router.add_get("/state", handle_state)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "localhost", PORT)
    await site.start()
    print(f"[SERVER] Escuchando en http://localhost:{PORT}")


# ═══════════════════════════════════════════════════════════════════════════
# TTS
# ═══════════════════════════════════════════════════════════════════════════

async def speak(text: str):
    print(f"[TTS] {text}")
    state["message"] = text
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        tmp = f.name
    communicate = edge_tts.Communicate(text, VOICE, rate=VOICE_RATE)
    await communicate.save(tmp)
    subprocess.run(["afplay", tmp], check=False)
    os.unlink(tmp)


# ═══════════════════════════════════════════════════════════════════════════
# CLIMA
# ═══════════════════════════════════════════════════════════════════════════

def get_weather() -> dict:
    """Retorna dict con temp, code y descripción."""
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=-12.0464&longitude=-77.0428"
            "&current=temperature_2m,weathercode"
            "&timezone=America%2FLima"
        )
        with urllib.request.urlopen(url, timeout=5) as r:
            data = json.loads(r.read())

        temp = round(data["current"]["temperature_2m"])
        code = data["current"]["weathercode"]

        descs = {
            0: "cielo completamente despejado",
            1: "parcialmente nublado", 2: "parcialmente nublado",
            3: "nublado", 45: "con neblina", 48: "con neblina densa",
            51: "con llovizna", 61: "con lluvia", 63: "con lluvia moderada",
            80: "con chubascos", 95: "con tormenta eléctrica",
        }
        desc = descs.get(code, "condiciones variables")
        return {"temp": temp, "code": code, "desc": desc,
                "speech": f"{temp} grados y {desc} en Lima"}
    except Exception as e:
        print(f"[CLIMA] Error: {e}")
        return {"temp": "--", "code": 0, "desc": "no disponible",
                "speech": "clima no disponible en este momento"}


# ═══════════════════════════════════════════════════════════════════════════
# TAREAS
# ═══════════════════════════════════════════════════════════════════════════

def read_tasks_file() -> list:
    if not TASKS_FILE.exists():
        return [
            {"text": "Revisar pull request del módulo de pagos", "priority": "alta",  "done": False},
            {"text": "Call con el equipo a las 15:00",           "priority": "media", "done": False},
            {"text": "Enviar reporte semanal",                   "priority": "baja",  "done": True},
            {"text": "Actualizar documentación de la API",       "priority": "media", "done": False},
        ]
    lines = [l.strip() for l in TASKS_FILE.read_text(encoding="utf-8").splitlines() if l.strip()]
    return [
        {"text": line.lstrip("✓").strip(), "priority": "media", "done": line.startswith("✓")}
        for line in lines
    ]

def tasks_to_speech(tasks: list) -> str:
    pending = [t for t in tasks if not t["done"]]
    if not pending:
        return "No tienes tareas pendientes para hoy. Todo al día, excelente trabajo."
    items = ". ".join(f"{i+1}: {t['text']}" for i, t in enumerate(pending))
    return f"Tienes {len(pending)} tareas pendientes. {items}. Te recomiendo empezar por la más urgente."


# ═══════════════════════════════════════════════════════════════════════════
# ABRIR UI
# ═══════════════════════════════════════════════════════════════════════════

def open_hud_both_screens():
    url = f"file://{UI_PATH}"

    # Abre primera ventana y la pone en pantalla completa con Cmd+Shift+F
    script = f'''
    tell application "Google Chrome"
        activate
        set newWindow to make new window
        set URL of active tab of newWindow to "{url}"
    end tell
    delay 1.5
    tell application "System Events"
        keystroke "f" using {{command down, shift down}}
    end tell
    '''
    try:
        subprocess.run(["osascript", "-e", script], timeout=10, check=False)
    except Exception:
        webbrowser.open(url)

    # Segunda ventana en la segunda pantalla
    time.sleep(1.5)
    try:
        script2 = f'''
        tell application "Google Chrome"
            set newWindow2 to make new window
            set URL of active tab of newWindow2 to "{url}"
        end tell
        delay 1.5
        tell application "System Events"
            keystroke "f" using {{command down, shift down}}
        end tell
        '''
        subprocess.run(["osascript", "-e", script2], timeout=10, check=False)
    except Exception:
        pass

    print(f"[UI] HUD abierto en pantalla completa: {url}")


# ═══════════════════════════════════════════════════════════════════════════
# ABRIR YOUTUBE
# ═══════════════════════════════════════════════════════════════════════════

def open_youtube():
    script = f'''
    tell application "Google Chrome"
        activate
        set newTab to make new tab at end of tabs of window 1
        set URL of newTab to "{YOUTUBE_URL}"
    end tell
    '''
    try:
        subprocess.run(["osascript", "-e", script], timeout=5, check=False)
    except Exception:
        webbrowser.open(YOUTUBE_URL)
    print("[YOUTUBE] Música de fondo activada.")


# ═══════════════════════════════════════════════════════════════════════════
# FLUJO PRINCIPAL
# ═══════════════════════════════════════════════════════════════════════════

async def run_jarvis_flow():
    global state

    # 1. Señal de palmada detectada → UI arranca boot sequence
    state["state"] = "clap"
    print("[JARVIS] Boot sequence iniciada en UI...")
    await asyncio.sleep(3.2)   # sincronizado con el boot de la UI

    # 2. Obtener clima
    print("[JARVIS] Obteniendo clima...")
    weather = await asyncio.get_event_loop().run_in_executor(None, get_weather)
    state["weather"] = weather
    print(f"[CLIMA] {weather['speech']}")

    # 3. Saludo
    hour = time.localtime().tm_hour
    momento = "buenos días" if hour < 12 else "buenas tardes" if hour < 19 else "buenas noches"
    tasks = read_tasks_file()
    pending_count = len([t for t in tasks if not t["done"]])

    greeting = (
        f"{momento}, {USER_NAME}. "
        f"{weather['speech']}. "
        f"{pending_count} tareas pendientes hoy."
    )
    state.update({"state": "greeting", "message": greeting})
    await speak(greeting)
    await asyncio.sleep(0.3)

    # 4. YouTube — último mensaje hablado, luego silencio
    state.update({"state": "youtube", "query": "Música de fondo activada"})
    await speak("Música activada.")
    open_youtube()

    # 5. Tareas — solo se muestran en pantalla, sin hablar
    await asyncio.sleep(1.5)
    speech_tasks = tasks_to_speech(tasks)
    state.update({"state": "tasks", "message": speech_tasks, "tasks": tasks})
    print(f"[TAREAS] Mostradas en UI (sin voz): {len(tasks)} tareas")

    # 6. Estado final — idle silencioso
    await asyncio.sleep(1)
    state.update({"state": "idle", "message": "SISTEMA EN ESPERA.", "query": ""})
    print("[JARVIS] Flujo completado. Esperando siguiente palmada.")


# ═══════════════════════════════════════════════════════════════════════════
# DETECCIÓN DE PALMADAS
# ═══════════════════════════════════════════════════════════════════════════

clap_times   = []
running_flow = False

def audio_listener(loop):
    global clap_times, running_flow

    pa = pyaudio.PyAudio()
    stream = pa.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=SAMPLE_RATE,
        input=True,
        frames_per_buffer=CHUNK
    )
    print("[MIC] Escuchando palmadas... (dos palmadas = activar)")
    last_clap = 0

    while True:
        try:
            data = stream.read(CHUNK, exception_on_overflow=False)
        except Exception:
            continue

        samples   = np.frombuffer(data, dtype=np.int16)
        amplitude = np.max(np.abs(samples))
        now       = time.time()

        if amplitude > CLAP_THRESHOLD and (now - last_clap) > CLAP_COOLDOWN:
            last_clap = now
            clap_times.append(now)
            print(f"[MIC] Palmada detectada — amplitud {amplitude}")
            clap_times = [t for t in clap_times if now - t < CLAP_WINDOW]

            if len(clap_times) >= 2 and not running_flow:
                clap_times.clear()
                running_flow = True
                print("[MIC] ✦ DOS PALMADAS — Activando J.A.R.V.I.S.")
                asyncio.run_coroutine_threadsafe(_run_flow(), loop)

async def _run_flow():
    global running_flow
    try:
        await run_jarvis_flow()
    finally:
        running_flow = False


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

async def main():
    await start_server()
    open_hud_both_screens()

    loop = asyncio.get_event_loop()
    audio_thread = threading.Thread(target=audio_listener, args=(loop,), daemon=True)
    audio_thread.start()

    print()
    print("=" * 55)
    print(f"  ◈  J.A.R.V.I.S.  —  Hola, {USER_NAME}")
    print("  ◈  Da DOS PALMADAS para activar el sistema")
    print(f"  ◈  UI: file://{UI_PATH}")
    print(f"  ◈  Estado: http://localhost:{PORT}/state")
    print("=" * 55)
    print()

    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
