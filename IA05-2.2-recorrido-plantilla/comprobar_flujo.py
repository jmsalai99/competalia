import json
import subprocess
import sys
import unittest

class FlujoCLI(unittest.TestCase):
    def ejecutar(self, cantidad):
        return subprocess.run(
            [sys.executable, "pedidos.py", str(cantidad), "10.00"],
            capture_output=True, text=True,
        )

    def test_pedido(self):
        normal = self.ejecutar(10)
        self.assertEqual(normal.returncode, 0)
        self.assertEqual(json.loads(normal.stdout), {"unidades": 10, "total_eur": "90.00"})
        print("CLI: 10 unidades -> 90.00 EUR")

    def test_rechazo(self):
        fallo = self.ejecutar(-1)
        self.assertEqual(fallo.returncode, 2)
        self.assertIn("cantidad negativa", fallo.stderr)
        print("CLI: cantidad negativa -> rechazada")

if __name__ == "__main__":
    unittest.main()
