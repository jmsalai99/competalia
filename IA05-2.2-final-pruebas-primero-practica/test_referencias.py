import unittest
from referencias import normalizar_referencia

class Referencias(unittest.TestCase):
    def test_espacios_y_minusculas(self):
        self.assertEqual(normalizar_referencia(" ab-12 "), "AB-12")

    def test_entrada_vacia(self):
        self.assertEqual(normalizar_referencia("  "), "")

    def test_codigo_existente(self):
        self.assertEqual(normalizar_referencia("AB-12"), "AB-12")

if __name__=="__main__":
    unittest.main()
