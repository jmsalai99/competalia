import argparse
import difflib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root=Path(__file__).parent
parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("refactor","documentacion","deuda"))
args=parser.parse_args()
names=("pedidos.py","test_pedidos.py")
def run(work,arguments):
    return subprocess.check_output([sys.executable,*arguments],cwd=work,encoding="utf-8",stderr=subprocess.STDOUT).strip()

if args.paso=="refactor":
    before=(root/"pedidos.py").read_text(encoding="utf-8").splitlines()
    after=(root/"pedidos-refactor.py").read_text(encoding="utf-8").splitlines()
    changes=list(difflib.unified_diff(before,after,fromfile="base",tofile="refactor",n=1,lineterm=""))
    for line in changes[:20]:
        print(line)
    print("Las funciones públicas no cambian de nombre.")
elif args.paso=="documentacion":
    with tempfile.TemporaryDirectory() as work:
        candidate=Path(work)
        for name in names:
            shutil.copyfile(root/name,candidate/name)
        suite=run(work,("-m","unittest","-q"))
        assert "Ran 3 tests" in suite
        shutil.copyfile(root/"pedidos-refactor.py",candidate/"pedidos.py")
        for channel,wanted in (("web","WEB-AB-12"),("almacen","ALM-AB-12")):
            got=run(work,("pedidos.py",channel," ab-12 "))
            assert got==wanted
            print(f"README: {channel} -> {got}")
        suite=run(work,("-m","unittest","-q"))
        assert "Ran 3 tests" in suite
        print(suite)
        print("Resultado: comandos y tres pruebas comprobados.")
else:
    print((root/"Informe-deuda.md").read_text(encoding="utf-8").strip())
