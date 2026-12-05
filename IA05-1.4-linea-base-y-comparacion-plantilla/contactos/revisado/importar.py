import csv
import json
import sys
from pathlib import Path


def importar(archivo, agenda):
    with open(archivo, encoding="utf-8", newline="") as entrada:
        for i, fila in enumerate(csv.DictReader(entrada), start=2):
            email = (fila.get("email") or "").strip().lower()
            nombre = (fila.get("nombre") or "").strip()
            if not email or not nombre:
                print(f"Fila {i}: INCOMPLETA")
                continue
            if email in agenda:
                print(f"Fila {i}: DUPLICADA")
                continue
            agenda[email] = nombre
            print(f"Fila {i}: CREADA")
    return agenda


if __name__ == "__main__":
    agenda = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    agenda = importar(sys.argv[1], agenda)
    for email, nombre in sorted(agenda.items()):
        print(f"{email}: {nombre}")
