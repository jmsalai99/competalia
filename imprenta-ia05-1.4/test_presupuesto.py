import unittest

from presupuesto import calcular


class CaracterizacionCalcular(unittest.TestCase):
    """Fija la conducta actual de calcular(); importes en céntimos."""

    def test_plazo_normal_sin_recargo(self):
        self.assertEqual(calcular(100, "normal"), 5000)

    def test_plazo_ausente_cobra_recargo_urgente(self):
        # Conducta observada: sin plazo se aplica el recargo de urgente.
        self.assertEqual(calcular(100, None), 7000)


if __name__ == "__main__":
    unittest.main()
