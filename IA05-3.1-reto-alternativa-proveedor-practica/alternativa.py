import argparse
from contextlib import closing
from pathlib import Path
import socket
import sqlite3
from urllib.error import URLError

import lab

MESSAGE = "¿Dónde está mi pedido de material 284?"
TICKET = "MSG-284"

def classify(endpoint, database):
    try:
        proposal, _ = lab.classify(MESSAGE, endpoint)
    except (URLError, TimeoutError, lab.ProviderUnavailable):
        print("Proveedor no disponible. Alternativa: revisión manual.")
        with closing(sqlite3.connect(database)) as conn, conn:
            conn.execute("CREATE TABLE IF NOT EXISTS pendientes (id TEXT PRIMARY KEY, mensaje TEXT NOT NULL)")
            change = conn.execute("INSERT OR IGNORE INTO pendientes VALUES (?, ?)", (TICKET, MESSAGE))
            copied = change.rowcount == 1
        print("Entrada conservada:", TICKET, "·", "nueva" if copied else "ya estaba en cola")
        return
    print("Proveedor disponible. Categoría:", lab.route_message(MESSAGE,proposal["categoria"]))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("paso",choices=("normal","caida","cola"))
    parser.add_argument("--cola",type=Path,default=Path("cola.sqlite3"))
    args=parser.parse_args()
    if args.paso=="normal":
        classify(lab.API,args.cola)
    elif args.paso=="caida":
        with socket.socket() as test:
            test.bind(("127.0.0.1",0))
            endpoint=f"http://127.0.0.1:{test.getsockname()[1]}/api/chat"
            print("Fallo controlado: puerto local reservado sin servicio.")
            classify(endpoint,args.cola)
            print("Repite la misma solicitud:")
            classify(endpoint,args.cola)
    else:
        if not args.cola.exists():
            raise SystemExit("Ejecuta antes el caso de caída.")
        with closing(sqlite3.connect(args.cola)) as conn:
            items=list(conn.execute("SELECT id, mensaje FROM pendientes"))
        print("Pendientes en la cola:",len(items))
        for key,message in items:
            print(key,"·",message)
        print("Decisión: revisión humana. Pedidos tramitados: 0.")

if __name__=="__main__":
    main()
