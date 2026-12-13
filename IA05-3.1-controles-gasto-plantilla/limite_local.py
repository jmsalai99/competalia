import argparse
from contextlib import closing
from datetime import datetime, timezone
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread

HOST = "127.0.0.1"
ROUTE = "/ia05-cuota-prueba"
CUPO = 1
BLOQUEADO = 2


def mes_actual():
    return datetime.now(timezone.utc).strftime("%Y-%m")


def reservar(registro, mes):
    with closing(sqlite3.connect(registro, timeout=5)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute(
            "CREATE TABLE IF NOT EXISTS cuota (mes TEXT PRIMARY KEY, llamadas INTEGER NOT NULL)"
        )
        db.execute("INSERT OR IGNORE INTO cuota VALUES (?, 0)", (mes,))
        resultado = db.execute(
            "UPDATE cuota SET llamadas = llamadas + 1 WHERE mes = ? AND llamadas < ?",
            (mes, CUPO),
        )
        return resultado.rowcount == 1


def intentar(registro, puerto):
    mes = mes_actual()
    if not reservar(registro, mes):
        print(f"Mes UTC {mes} | Bloqueado antes de enviar.")
        return BLOQUEADO

    with closing(HTTPConnection(HOST, puerto, timeout=5)) as cliente:
        cliente.request("POST", ROUTE, body=b"{}", headers={"Content-Type": "application/json"})
        with cliente.getresponse() as respuesta:
            print(f"Mes UTC {mes} | HTTP {respuesta.status} local.")
            return 0 if respuesta.status == 204 else 1


class RegistroLocal(BaseHTTPRequestHandler):
    emitidas = 0

    def do_POST(self):
        if self.path != ROUTE:
            self.send_error(404)
            return
        self.rfile.read(int(self.headers["Content-Length"]))
        RegistroLocal.emitidas += 1
        self.send_response(204)
        self.end_headers()

    def log_message(self, format, *args):
        return


def demostrar(registro):
    RegistroLocal.emitidas = 0
    with HTTPServer((HOST, 0), RegistroLocal) as servidor:
        hilo = Thread(target=servidor.serve_forever, daemon=True)
        hilo.start()
        aceptados = 0
        print(f"Cuota local: {CUPO} petición por mes UTC.")
        try:
            for numero in (1, 2):
                turno = subprocess.run(
                    [sys.executable, __file__, "intentar", "--registro", str(registro),
                     "--puerto", str(servidor.server_port)],
                    env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"},
                    encoding="utf-8", capture_output=True, timeout=15,
                )
                if turno.returncode not in (0, BLOQUEADO):
                    raise RuntimeError(turno.stderr.strip() or turno.stdout.strip())
                print(f"Intento {numero}: {turno.stdout.strip()}")
                aceptados += turno.returncode == 0
        finally:
            servidor.shutdown()
            hilo.join()
    emitidas = RegistroLocal.emitidas
    if emitidas != aceptados or emitidas > CUPO:
        raise RuntimeError(f"El servidor recibió {emitidas} POST. Se esperaba {aceptados}.")
    print(f"POST recibidos en loopback: {emitidas}. Peticiones facturables: 0.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Tope mensual del cliente para la práctica local")
    sub = parser.add_subparsers(dest="accion", required=True)
    demo = sub.add_parser("demo")
    demo.add_argument("--registro", type=Path)
    client = sub.add_parser("intentar")
    client.add_argument("--registro", type=Path, required=True)
    client.add_argument("--puerto", type=int, required=True)
    args = parser.parse_args()
    if args.accion == "intentar":
        return intentar(args.registro, args.puerto)
    if args.registro is not None:
        return demostrar(args.registro)
    with TemporaryDirectory(prefix="ia05-cuota-") as carpeta:
        return demostrar(Path(carpeta) / "cuota.sqlite3")


if __name__ == "__main__":
    raise SystemExit(main())
