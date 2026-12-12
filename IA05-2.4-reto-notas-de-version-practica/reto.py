import argparse
import os
from pathlib import Path
import subprocess
from agente import revisar

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("base","revisar","contrastar"))
args=parser.parse_args()
root=Path(__file__).parent
repo=root/"historial-local"
def git(*args):
    env={**os.environ,"GIT_CONFIG_NOSYSTEM":"1","GIT_CONFIG_GLOBAL":os.devnull}
    return subprocess.check_output(["git","-C",str(repo),"-c","core.hooksPath=.git/hooks",
                                    "-c","commit.gpgsign=false",*args],env=env,encoding="utf-8")
def prepare():
    if not (repo/".git").exists():
        repo.mkdir(exist_ok=True)
        git("init","-q")
        git("config","user.name","Equipo de práctica")
        git("config","user.email","practica@example.invalid")
        for index,message in enumerate((root/"Cambios-ficticios.txt").read_text(encoding="utf-8").splitlines(),1):
            (repo/"registro.txt").write_text(f"{index}: {message}",encoding="utf-8")
            git("add","registro.txt")
            git("commit","-qm",message)
    log=git("log","-20","--oneline")
    (root/"Historial.txt").write_text(log,encoding="utf-8")
    return log
if args.paso=="base":
    log=prepare()
    print(f"Git local · {len(log.splitlines())} commits didácticos.")
    print("\n".join(log.splitlines()[:7]))
elif args.paso=="revisar":
    prepare()
    revisar()
else:
    log=prepare()
    supported=[m for m in log.splitlines() if "referencias vacías con un mensaje" in m or "comando de almacén en el README" in m]
    for evidence in supported:
        print("Evidencia Git:",evidence)
    assert len(supported)==2
    print((root/"Notas-revisadas.md").read_text(encoding="utf-8").strip())
