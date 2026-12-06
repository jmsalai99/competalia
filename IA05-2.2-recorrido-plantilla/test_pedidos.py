import unittest
from pedidos import total

class Pedidos(unittest.TestCase):
    def test_pedido_habitual(self):
        self.assertEqual(str(total(12, "10.00")), "108.00")

    def test_limite_exacto_aplica_descuento(self):
        self.assertEqual(str(total(10, "10.00")), "90.00")

    def test_justo_debajo_del_limite_sin_descuento(self):
        self.assertEqual(str(total(9, "10.00")), "90.00")

    def test_cantidad_negativa_se_rechaza(self):
        with self.assertRaisesRegex(ValueError, "cantidad negativa"):
            total(-1, "10.00")
