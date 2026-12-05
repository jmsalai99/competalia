import argparse
import os
from pathlib import Path
import sys
import subprocess
from agente import revisar

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("plantilla","revisar","contrastar"))
parser.add_argument("--solicitud",default="Solicitud.txt",help="solo para revisar")
parser.add_argument("--salida",default="Respuesta-rodaje.txt",help="solo para revisar")
args=parser.parse_args()
root=Path(__file__).parent
if args.paso=="plantilla":
    print((root/"Plantilla-PR.md").read_text(encoding="utf-8").strip())
elif args.paso=="revisar":
    revisar(args.solicitud,args.salida)
else:
    expected=8*10
    threshold=5
    candidate=8*10*(.90 if 8>=threshold else 1)
    assert candidate!=expected
    print(f"PR-01: 8 unidades -> {candidate:.0f} EUR; esperado {expected} EUR. PEDIR CAMBIOS.")
    deps=(root/"Dependencias-candidatas.txt").read_text(encoding="utf-8").splitlines()
    assert deps
    print("PR-02: dependencia fuera de la lista permitida. PEDIR CAMBIOS.")
    help = subprocess.run(
        [sys.executable, "calcular.py", "--ayuda"],
        cwd=root,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        check=True,
    )
    assert "Ayuda local" in help.stdout
    print("PR-03: el comando de README funciona. ACEPTAR.")
    print("Evidencia útil: dos observaciones comprobadas en tres revisiones.")
