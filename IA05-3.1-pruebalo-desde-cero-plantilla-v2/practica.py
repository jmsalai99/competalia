"""Valida JSON de soporte y proyecta el coste a partir del uso por llamada."""
from decimal import Decimal
from pathlib import Path
import argparse
import json

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def validate(path):
    expected = read(Path(__file__).with_name("REFERENCIA.json"))
    ids = {row["id"] for row in expected}
    data = read(path)
    if not isinstance(data, list) or len(data) != len(ids):
        raise ValueError(f"Se esperaban {len(ids)} objetos JSON.")
    valid = {"envio", "factura", "devolucion", "revisar"}
    by_id = {}
    for row in data:
        if not isinstance(row, dict) or set(row) != {"id", "categoria"}:
            raise ValueError("Cada objeto debe contener id y categoria.")
        ident, category = row["id"], row["categoria"]
        if type(ident) is not int or ident not in ids or ident in by_id:
            raise ValueError(f"Identificador repetido o inválido: {ident!r}.")
        if not isinstance(category, str) or category not in valid:
            raise ValueError(f"Categoría inválida en caso {ident}: {category!r}.")
        by_id[ident] = category
    return sum(by_id[row["id"]] == row["categoria"] for row in expected), len(ids)

def cost(path):
    row = read(path)
    tokens = [row["entrada"], row["salida"]]
    rates = [Decimal(str(row["precio_entrada"])), Decimal(str(row["precio_salida"]))]
    if any(type(n) is not int or n < 0 for n in tokens):
        raise ValueError("Los tokens deben ser números enteros positivos o cero.")
    if any(not rate.is_finite() or rate < 0 for rate in rates):
        raise ValueError("Las tarifas deben ser números no negativos.")
    value = sum(n * rate for n, rate in zip(tokens, rates)) / 1_000_000
    print(f"Entrada: {tokens[0]} tokens | Salida: {tokens[1]} tokens")
    print(f"1 llamada: {value:.6f} USD | 1.000 llamadas iguales: {value * 1000:.2f} USD")

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("accion", choices=("validar", "coste"))
parser.add_argument("archivos", nargs="+")
args = parser.parse_args()
failed = False
for path in args.archivos:
    try:
        if args.accion == "validar":
            score, total = validate(path)
            print(f"{Path(path).name}: JSON válido | {score}/{total} categorías correctas.")
        else:
            cost(path)
    except (ValueError, OSError, KeyError, ArithmeticError) as error:
        print(f"{Path(path).name}: RECHAZADO | {error}")
        failed = True
raise SystemExit(int(failed))
