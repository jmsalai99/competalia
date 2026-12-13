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

data=cases("clasificador.csv")
ref={r["caso"]:r["esperado"] for r in data}
valid={"pedido","factura","incidencia","revisión"}

def classify(response):
    if set(response)!=set(ref):
        raise ValueError("Faltan o sobran identificadores.")
    if any(type(value) is not str or value not in valid for value in response.values()):
        raise ValueError("Una categoría no pertenece al esquema.")
    return response

def failure():
    print(f'C13 · {next(r["mensaje"] for r in data if r["caso"]=="C13")}')
    try:
        classify({**ref,"C13":"urgente"})
    except ValueError as error:
        print(f"RECHAZADO · {error}")
        print("El caso mezcla dos intenciones. Ruta prevista: revisión humana.")
        return 2
    raise RuntimeError("Falló la prueba del esquema.")

def model_rows():
    for slug,title in models.items():
        response=classify(read(f"{slug}.json"))
        matches=sum(response[key]==label for key,label in ref.items())
        yield title,matches,response["C13"]

def verify():
    print(f"Lote: {len(ref)} casos | cuatro categorías | identificadores sin duplicados.")
    for title,hits,category in model_rows():
        print(f"{title}: {hits}/{len(ref)} | C13: {category}")
    print("C13: el caso mixto queda para revisión; la aplicación no tramita pedidos.")

actions={"fallo":failure,"peticion":request_for,"modelos":verify,"verificar":verify}
raise SystemExit(actions[sys.argv[1]]() or 0)
