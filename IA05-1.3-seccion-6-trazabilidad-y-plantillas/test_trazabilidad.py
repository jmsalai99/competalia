import csv
import subprocess
import sys
import unittest
from pathlib import Path


class Lote(unittest.TestCase):
    def test_salida_y_trazabilidad(self):
        subprocess.run([sys.executable, "-B", "normalizar.py"], check=True)
        def leer(nombre):
            with Path(nombre).open(encoding="utf-8-sig", newline="") as f:
                return list(csv.DictReader(f))
        ok = leer("normalizados.csv")
        revisar = leer("revision.csv")
        self.assertEqual([(r["fila_origen"], r["id"], r["unidades"]) for r in ok],
                         [("2", "P-101", "24"), ("6", "P-104", "0")])
        self.assertEqual([ok[0][k] for k in ("cantidad_original", "unidad_original", "regla")],
                         ["2", "cajas", "cajas × 12"])
        self.assertEqual([(r["fila_origen"], r["motivo"]) for r in revisar],
                         [("3", "Falta la cantidad"), ("4", "Identificador repetido"),
                          ("5", "Unidad fuera del diccionario")])
        self.assertTrue(all(not r["unidades"] for r in revisar))
