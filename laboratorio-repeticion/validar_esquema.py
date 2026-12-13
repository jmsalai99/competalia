"""Valida respuestas con ESQUEMA.json (jsonschema) y cuenta aciertos frente a clasificador.csv.
Uso: python validar_esquema.py claude.json [gpt.json ...]"""
import csv, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator

here = Path(__file__).resolve().parent
schema = json.loads((here / "ESQUEMA.json").read_text(encoding="utf-8-sig"))
with (here / "clasificador.csv").open(encoding="utf-8-sig", newline="") as f:
    ref = {r["caso"]: r["esperado"] for r in csv.DictReader(f)}
validator = Draft202012Validator(schema)
for name in sys.argv[1:]:
    answer = json.loads((here / name).read_text(encoding="utf-8-sig"))
    errors = [e.message for e in validator.iter_errors(answer)]
    if errors:
        print(f"{name}: FORMATO NO VÁLIDO · {'; '.join(errors)}")
        continue
    misses = [f"{k} (dio {answer[k]}, esperado {v})" for k, v in ref.items() if answer[k] != v]
    print(f"{name}: formato válido · {len(ref) - len(misses)}/{len(ref)} · revisar: {', '.join(misses) or 'ninguno'}")
