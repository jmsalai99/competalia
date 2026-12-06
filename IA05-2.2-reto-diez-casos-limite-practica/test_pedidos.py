import unittest
from pedidos import total

class Pedidos(unittest.TestCase):
    def test_pedido_habitual(self):
        self.assertEqual(str(total(12, "10.00")), "108.00")
