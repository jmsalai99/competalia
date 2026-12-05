import argparse
from pathlib import Path
import subprocess
import sys
from agente import critique

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("mapa","revisar","comprobar"))
args=parser.parse_args()
root=Path(__file__).parent
if args.paso=="mapa":
    for filename in ("app.py","presupuesto.py","lote.py"):
        lines=(root/filename).read_text(encoding="utf-8-sig").splitlines()
        for i,line in enumerate(lines,1):
            if any(token in line for token in ("import calcular","def calcular(","+ 2000","def main(")):
                print(f"{filename}:{i}: {line.strip()}")
    print("Entrada: app.py. Cálculo: presupuesto.py. Dos presupuestos: lote.py.")
elif args.paso=="revisar":
    critique()
else:
    commands=[("app.py","100","--plazo","normal"),("app.py","100"),("lote.py",)]
    for cmd in commands:
        print("> python "+" ".join(cmd),flush=True)
        subprocess.run([sys.executable,*cmd],cwd=root,check=True)
    print("Respuestas registradas en Cinco-preguntas.md")
