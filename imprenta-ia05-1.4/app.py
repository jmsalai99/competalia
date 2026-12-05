import argparse

from presupuesto import calcular

parser = argparse.ArgumentParser(description="Imprenta de ejemplo")
parser.add_argument("copias", type=int)
parser.add_argument("--plazo", choices=("normal", "urgente"))
args = parser.parse_args()
total = calcular(args.copias, args.plazo)
print(f"Presupuesto: {total / 100:.2f} EUR")
