import argparse
from pathlib import Path
import subprocess
import sys
import unittest


class Presupuestos(unittest.TestCase):
    def importe(self, *argumentos):
        resultado = subprocess.run(
            [sys.executable, str(carpeta / "app.py"), "100", *argumentos],
            check=True, capture_output=True, text=True,
        )
        return resultado.stdout.strip()

    def test_plazo_normal(self):
        self.assertEqual(self.importe("--plazo", "normal"), "Presupuesto: 50.00 EUR")

    def test_plazo_vacio(self):
        self.assertEqual(self.importe(), "Presupuesto: 70.00 EUR")

    def test_plazo_urgente(self):
        self.assertEqual(self.importe("--plazo", "urgente"), "Presupuesto: 70.00 EUR")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("carpeta", type=Path)
    carpeta = parser.parse_args().carpeta
    unittest.main(argv=[sys.argv[0]], verbosity=2)
