"""Comprueba las categorías contra la referencia, identificador a identificador."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archivo", nargs="+", type=Path)
args = parser.parse_args()
reference = json.loads(Path(__file__).with_name("REFERENCIA.json").read_text(encoding="utf-8"))
failed = False
for path in args.archivo:
    try:
        replies = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(replies, list) or not all(isinstance(row, dict) for row in replies):
            raise ValueError("Se esperaba un array JSON de objetos.")
        ids = [row.get("id") for row in replies]
        if any(type(ident) is not int for ident in ids) or ids != [row["id"] for row in reference]:
            raise ValueError("Los ID deben ser enteros y aparecer una sola vez en el orden original.")
        errors = [(want["id"], want["categoria"], got.get("categoria"))
                  for want, got in zip(reference, replies) if got.get("categoria") != want["categoria"]]
        print(f"{path.name}: {len(reference) - len(errors)}/{len(reference)}")
        for ident, expected, actual in errors:
            print(f"  Caso {ident}: se esperaba {expected}; llegó {actual!r}")
        failed |= bool(errors)
    except (OSError, ValueError) as error:
        print(f"{path.name}: {error}")
        failed = True
raise SystemExit(int(failed))
