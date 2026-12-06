import argparse
import ast
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from agente import revisar

root=Path(__file__).parent
parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("antes","revisar","despues"))
args=parser.parse_args()
if args.paso=="revisar":
    revisar()
else:
    key="test_referencias.py"
    with tempfile.TemporaryDirectory() as work:
        candidate=Path(work)
        for name in (key,"referencias.py"):
            shutil.copyfile(root/name,candidate/name)
        tests=candidate/key
        frozen=hashlib.sha256(tests.read_bytes()).hexdigest()
        if args.paso=="despues":
            generated=(root/"Respuesta-rodaje.txt").read_text(encoding="utf-8").strip()
            fence=chr(96)*3
            source=generated.replace(fence+"python","").replace(fence,"").strip()
            canonical='def normalizar_referencia(valor):\n    return valor.strip().upper()'
            if ast.dump(ast.parse(source))!=ast.dump(ast.parse(canonical)):
                raise SystemExit("Propuesta fuera del alcance de este ejercicio; revísala antes de aplicarla.")
            (candidate/"referencias.py").write_text(source,encoding="utf-8")
            print("Aplicado solamente a referencias.py",flush=True)
        print("> python -B -m unittest -v",flush=True)
        result=subprocess.run([sys.executable,"-B","-m","unittest","-v"],cwd=candidate,
                              encoding="utf-8",capture_output=True)
        for line in result.stderr.splitlines():
            if line.startswith(("test_","Ran","FAILED","OK")):
                print(line)
        assert hashlib.sha256(tests.read_bytes()).hexdigest()==frozen
        print("SHA-256 de las pruebas: sin cambios.")
        assert result.returncode==(1 if args.paso=="antes" else 0)
