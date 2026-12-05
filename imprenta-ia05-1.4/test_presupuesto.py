import unittest
from presupuesto import calcular


class TestPresupuesto(unittest.TestCase):
    # Caracterizan la línea base observada; no son política aprobada.
    def test_plazo_normal(self):
        self.assertEqual(calcular(100, "normal"), 5000)

    def test_plazo_ausente(self):
        self.assertEqual(calcular(100, None), 7000)
