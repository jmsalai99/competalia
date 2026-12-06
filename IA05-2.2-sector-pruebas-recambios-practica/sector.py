import argparse

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("contrato","mutacion","estable"))
args=parser.parse_args()
known={"CR-12","FR-208"}
cases=[("CR-12",True),(" CR-12 ",True),("CR-123",False),("CR-012",False),("",False),
       ("FR-208",True),("FR-2080",False)]
if args.paso=="contrato":
    print("Contrato de recambios v1: coincidencia exacta tras quitar espacios exteriores.")
    for value,truth in cases:
        print(f"  {value!r} -> {'ENCONTRADA' if truth else 'NO ENCONTRADA'}")
else:
    errors=0
    for value,truth in cases:
        normalized=value.strip()
        observed=any(normalized.startswith(k) for k in known) if args.paso=="mutacion" else normalized in known
        print(f"Entrada {value!r}: esperado {truth}; obtenido {observed}")
        errors+=observed!=truth
    print(f"Fallos detectados: {errors}/{len(cases)}")
    raise SystemExit(2 if errors else 0)
