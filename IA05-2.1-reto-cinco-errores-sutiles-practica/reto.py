import argparse
from pathlib import Path
import subprocess
import sys
from agente import revisar

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("base","revisar","contrastar"))
args=parser.parse_args()
root=Path(__file__).parent
if args.paso=="base":
    print((root/"Lista-borrador.md").read_text(encoding="utf-8"))
elif args.paso=="revisar":
    revisar()
else:
    for folder in ("base","propuesta"):
        p=root/folder/"pedidos.py"
        print(f"> python {folder}/pedidos.py 8 10.00",flush=True)
        subprocess.run([sys.executable,str(p),"8","10.00"],check=True)
    print("Lista revisada: prueba el umbral y confirma la dependencia.")
