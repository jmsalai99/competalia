import unittest
from presupuesto import calcular


class CaracterizacionImprenta(unittest.TestCase):
    # Conducta observada el 05/12/2026, no política aprobada por negocio.
    def test_100_copias_plazo_normal(self):
        self.assertEqual(calcular(100, "normal"), 5000)  # 50,00 €

    def test_100_copias_plazo_ausente(self):
        self.assertEqual(calcular(100, None), 7000)  # 70,00 €, igual que urgente


if __name__ == "__main__":
    unittest.main(verbosity=2)
