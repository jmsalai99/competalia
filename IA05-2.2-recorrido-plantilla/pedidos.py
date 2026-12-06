import argparse
from decimal import Decimal
import json

MINIMO = 10

def total(cantidad, precio):
    if cantidad < 0:
        raise ValueError("cantidad negativa")
    importe = cantidad * Decimal(precio)
    if cantidad >= MINIMO:
        importe *= Decimal("0.90")
    return importe.quantize(Decimal("0.01"))

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description="Gestor de pedidos")
    cli.add_argument("cantidad", type=int)
    cli.add_argument("precio")
    args = cli.parse_args()
    try:
        importe = total(args.cantidad, args.precio)
    except ValueError as error:
        cli.error(str(error))
    print(json.dumps({"unidades": args.cantidad, "total_eur": str(importe)}))
