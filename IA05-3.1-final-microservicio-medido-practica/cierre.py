import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import json
from pathlib import Path
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request,urlopen
import lab

root=Path(__file__).parent
class Classifier(BaseHTTPRequestHandler):
    def log_message(self,*args):
        return
    def do_POST(self):
        size=self.headers.get("Content-Length","0")
        if not size.isascii() or not size.isdecimal() or len(size)>4:
            self.send_error(400)
            return
        size=int(size)
        if self.path!="/clasificar" or not 1<=size<=1600:
            self.send_error(400)
            return
        try:
            message=json.loads(self.rfile.read(size))["texto"]
            if not isinstance(message,str) or not 1<=len(message)<=320:
                raise ValueError("texto fuera de rango")
            result,usage=lab.classify(message)
        except (ValueError,TypeError,KeyError):
            self.send_error(400)
            return
        except lab.ProviderUnavailable:
            self.send_error(503)
            return
        data={"categoria":lab.route_message(message,result["categoria"]),**usage}
        body=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)

@contextmanager
def serve():
    with ThreadingHTTPServer(("127.0.0.1",0),Classifier) as server:
        worker=Thread(target=server.serve_forever,daemon=True)
        worker.start()
        try:
            yield server.server_port
        finally:
            server.shutdown()
            worker.join()

def ask(port,text):
    request=Request(f"http://127.0.0.1:{port}/clasificar",json.dumps({"texto":text}).encode(),
                    {"Content-Type":"application/json"})
    try:
        with urlopen(request,timeout=60) as response:
            return response.status,json.load(response)
    except HTTPError as error:
        return error.code,{}

def measure():
    rows=lab.read_cases("clasificador.csv")
    with serve() as port, ThreadPoolExecutor(max_workers=4) as pool:
        def evaluate(case):
            status,data=ask(port,case["mensaje"])
            return {"caso":case["caso"],"esperado":case["esperado"],"http":status,**data}
        outcomes=list(pool.map(evaluate,rows))
    if any(row["http"]!=200 for row in outcomes):
        raise SystemExit("Lote incompleto. No se reemplazaron las mediciones guardadas.")
    (root/"mediciones.json").write_text(json.dumps(outcomes,ensure_ascii=False,indent=2),encoding="utf-8")

def report():
    rows=json.loads((root/"mediciones.json").read_text(encoding="utf-8"))
    correct=sum(row["categoria"]==row["esperado"] for row in rows)
    print("Modelo:",", ".join(sorted({row["modelo"] for row in rows})))
    print(f"Aciertos: {correct}/{len(rows)}.")
    for name in ("entrada","salida","lectura_cache","escritura_cache"):
        values=[row[name] for row in rows]
        print(f"Tokens {name}: {sum(values) if all(isinstance(value,int) for value in values) else 'no informado'}")
    print("Coste facturado por caso: no disponible con esta conexión.")
    print("Límites: 320 caracteres por texto; validación JSON; revisión de dudosos.")

parser=argparse.ArgumentParser()
parser.add_argument("paso",choices=("consulta","medir","informe"))
args=parser.parse_args()
if args.paso=="consulta":
    with serve() as port:
        print("POST local /clasificar · modelo",lab.MODEL)
        print(*ask(port,"¿Dónde está mi pedido de material 284?"))
        print("POST con texto vacío:",ask(port,"")[0],"(sin llamada al proveedor)")
elif args.paso=="medir":
    measure()
    report()
else:
    report()
