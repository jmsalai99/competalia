import unittest
from pedidos import publicar_almacen, publicar_web

class Etiquetas(unittest.TestCase):
    def test_web(self):
        self.assertEqual(publicar_web(" ab-12 "), "WEB-AB-12")

    def test_almacen(self):
        self.assertEqual(publicar_almacen(" ab-12 "), "ALM-AB-12")

    def test_codigo_vacio(self):
        for publicar in (publicar_web, publicar_almacen):
            with self.subTest(canal=publicar.__name__):
                with self.assertRaisesRegex(ValueError, "código vacío"):
                    publicar("  ")
