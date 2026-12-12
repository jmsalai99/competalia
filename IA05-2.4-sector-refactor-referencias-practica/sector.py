import argparse
import difflib

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("base","refactor","verificar"))
args=parser.parse_args()
from pathlib import Path
import referencias_base as original
import referencias_refactor as changed
root=Path(__file__).parent
before=(root/"referencias_base.py").read_text(encoding="utf-8")
after=(root/"referencias_refactor.py").read_text(encoding="utf-8")
if args.paso=="base":
    print("Situación: tienda y almacén duplican la limpieza de referencias.")
    print(before)
    print("Contrato: conservar los prefijos TD- y AL-.")
elif args.paso=="refactor":
    for line in difflib.unified_diff(before.splitlines(),after.splitlines(),fromfile="base",tofile="propuesta",lineterm=""):
        print(line)
else:
    inputs=(" cr-12 ","A4")
    for value in inputs:
        for channel in ("tienda","almacen"):
            got=getattr(changed,channel)(value)
            assert got==getattr(original,channel)(value),(channel,value,got)
            print(f"{channel}: {value!r} -> {got}")
    print("Relevo: python sector.py verificar. Pendiente: formato de otros canales.")
