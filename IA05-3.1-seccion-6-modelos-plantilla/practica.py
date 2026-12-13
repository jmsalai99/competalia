from pathlib import Path
import json

root = Path(__file__).resolve().parent
models = {"claude":"Claude Sonnet 5.5", "gpt":"GPT-6.2 Sol", "gemini":"Gemini 4 Neon (Low)"}

def read(name):
    return json.loads((root / name).read_text(encoding="utf-8-sig"))

def responses():
    for slug, model in models.items():
        yield model, read(f"{slug}.json")

import socket
import subprocess
import sys

normal = {"canal":"soporte de logística","hora":None,"version":"2026-11-18"}
missing = {"canal":None,"hora":None,"version":None}

def unavailable():
    print("Ejercicio: servicio local de prueba sin escucha.")
    with socket.socket() as reserved:
        reserved.bind(("127.0.0.1",0))
        for attempt in (1,2):
            try:
                with socket.create_connection(reserved.getsockname(),timeout=.4):
                    raise RuntimeError("Puerto de prueba ocupado de forma imprevista.")
            except OSError:
                print(f"Intento {attempt}/2: conexión local no disponible.")
    incident = {
        "consulta":"¿Qué canal lleva la consulta y a qué hora se puede recoger?",
        "intentos":2,
        "estado":"pendiente",
        "recogidas_tramitadas":0,
    }
    (root / "incidencia-pendiente.json").write_text(json.dumps(incident, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DETENIDO | recogidas tramitadas: 0.")
    print("Consulta guardada: incidencia-pendiente.json")
    return 2

def compare():
    failures = 0
    for model, result in responses():
        available=result.get("recuperado",{})
        archived=result.get("solo_archivada",{})
        ok=available==normal and archived==missing
        failures += not ok
        if ok:
            print(f"{model}: canal confirmado | hora pendiente | archivo solo: detener")
        else:
            print(f"{model}: revisar resultado frente a la ficha vigente.")
    return 2 if failures else 0

def reread():
    kwargs=dict(cwd=root,check=False)
    first=subprocess.run([sys.executable,"consultar_fuente.py"],**kwargs)
    second=subprocess.run([sys.executable,"consultar_fuente.py","--solo-historica"],**kwargs)
    return 0 if (first.returncode,second.returncode)==(0,2) else 2

commands={"fallo":unavailable,"modelos":compare,"verificar":reread}
raise SystemExit(commands[sys.argv[1]]())
