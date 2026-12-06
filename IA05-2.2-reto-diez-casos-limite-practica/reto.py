import argparse
import subprocess
import sys
from pedidos import total
from agente import revisar

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("base","revisar","contrastar"))
args=parser.parse_args()
if args.paso=="base":
    print("> python -m unittest -v",flush=True)
    subprocess.run([sys.executable,"-m","unittest","-v"],check=True)
    print("Solo se prueba el caso habitual de 12 unidades.")
elif args.paso=="revisar":
    revisar()
else:
    expected={9:"90.00",10:"90.00",12:"108.00"}
    for cantidad,salida in expected.items():
        observed=str(total(cantidad,"10.00"))
        assert observed==salida,(cantidad,observed)
        print(f"{cantidad} unidades: {observed} EUR (esperado: {salida})")
    try:
        total(-1,"10.00")
    except ValueError:
        print("-1 unidad: rechazo observado")
    else:
        raise SystemExit("El rechazo esperado no se ha producido")
    print("Casos añadidos para revisión: 9, 10 y -1 unidades.")
