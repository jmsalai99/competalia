from pathlib import Path
import csv
import json
import re
import sys

root=Path(__file__).resolve().parent
models={"claude":"Claude Sonnet 5.5","gpt":"GPT-6.2 Sol","gemini":"Gemini 4 Neon (Low)"}

def read(name):
    return json.loads((root/name).read_text(encoding="utf-8-sig"))

def cases(name):
    with (root/name).open(encoding="utf-8-sig",newline="") as stream:
        return list(csv.DictReader(stream))

def request_for(variant=""):
    path=root/(f"PETICION-{variant.upper()}.txt" if variant else "PETICION.txt")
    print(path.name)
    print(path.read_text(encoding="utf-8").splitlines()[0])

table=cases("evaluacion.csv")
ref={x["caso"]:x["esperado"] for x in table if x["perfil"]=="público"}
manual=(root/"manuales.md").read_text(encoding="utf-8-sig")
quantities={"Manual BR-40 §2":30,"Manual BR-4 §2":90,"Manual BR-40 §4":5,"NO CONSTA":None}

def retrieve(model, exact):
    for candidate,value in (("BR-40",30),("BR-4",90)):
        if candidate==model or not exact and candidate.startswith(model):
            return f"Manual {candidate} §2",value
    return "NO CONSTA",None

def failure():
    citation,days=retrieve("BR-4",exact=False)
    print(f"Consulta: filtro del BR-4.")
    print(f"Coincidencia de prefijo: {citation} | {days} días.")
    print("FALLO: el código del equipo no coincide. Esa cita es del BR-40.")
    return 2

def methods():
    print("BR-4 y BR-40 son identificadores distintos.")
    print("El caso público de diagnóstico se prepara sin pasajes de servicio técnico.")
    request_for()

def compare():
    for slug,title in models.items():
        rows=read(f"{slug}.json")
        if set(rows)!=set(ref):
            raise ValueError("No coinciden los casos públicos de la respuesta.")
        hits=sum(rows[key]=={"cita":cite,"valor":quantities[cite]} for key,cite in ref.items())
        print(f"{title}: {hits}/{len(ref)} | BR-4: {rows['E02']['valor']} días | diagnóstico público: {rows['E06']['cita']}")

def verify():
    for model in ("BR-40","BR-4","BR-99"):
        citation,days=retrieve(model,exact=True)
        print(f"{model} · {citation}"+(f" · {days} días" if days else ""))
    print("Diagnóstico con perfil público: NO CONSTA.")
    section=re.search(r"## BR-40 · §9 Servicio \(técnico\)\s+([^\n]+)",manual)
    if not section:
        raise RuntimeError("Falta la evidencia del caso técnico.")
    print("Perfil técnico de prueba: Servicio BR-40 §9 | comprobado localmente.")
    print("Diez casos: nueve consultas públicas más un control técnico local.")

actions={"fallo":failure,"peticion":methods,"modelos":compare,"verificar":verify}
raise SystemExit(actions[sys.argv[1]]() or 0)
