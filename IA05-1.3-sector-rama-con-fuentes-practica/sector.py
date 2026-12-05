import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root=Path(__file__).parent
parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("base","rama","comprobar"))
args=parser.parse_args()

def git(repo,*cmd):
    env={**os.environ,"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull}
    return subprocess.check_output(["git","-C",str(repo),"-c","core.hooksPath=.git/hooks",
                                    "-c","commit.gpgsign=false",*cmd],env=env,encoding="utf-8").strip()

if args.paso=="base":
    print((root/"Encargo.md").read_text(encoding="utf-8").strip())
else:
    with tempfile.TemporaryDirectory() as work:
        repo=Path(work)
        for n in ("entradas.csv","validar_rama.py"):
            (repo/n).write_bytes((root/n).read_bytes())
        target=repo/"normalizar.py"
        target.write_bytes((root/"normalizar-base.txt").read_bytes())
        git(repo,"init","-q","-b","main")
        git(repo,"config","user.name","Equipo de práctica")
        git(repo,"config","user.email","practica@example.invalid")
        git(repo,"add",".")
        git(repo,"commit","-qm","Punto de partida sintético")
        git(repo,"switch","-c","fix/identificadores")
        print("Rama actual:",git(repo,"branch","--show-current"),flush=True)
        if args.paso=="comprobar":
            cold=subprocess.run([sys.executable,"-B","validar_rama.py"],cwd=repo,capture_output=True,text=True,encoding="utf-8")
            print("Antes de la corrección:",cold.stdout.splitlines()[0],flush=True)
            assert cold.returncode==1
        target.write_bytes((root/"normalizar-propuesta.txt").read_bytes())
        touched=git(repo,"diff","--name-only")
        print("Archivo cambiado:",touched,flush=True)
        assert touched=="normalizar.py"
        if args.paso=="rama":
            print(git(repo,"diff","--","normalizar.py"))
        else:
            subprocess.run([sys.executable,"-B","validar_rama.py"],cwd=repo,check=True)
            print("Fuente: entradas.csv v1. Queda pendiente la política de duplicados.")
