import tempfile
import unittest
from pathlib import Path

from importar import importar


def lote(directorio: Path, texto: str) -> Path:
    ruta = directorio / "lote.csv"
    ruta.write_text(texto, encoding="utf-8")
    return ruta


class CaracterizacionImportador(unittest.TestCase):
    # Conducta observada el 05/12/2026 en importar.py, no regla aprobada.
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.base = self.dir / "base.csv"  # base vacía y desechable

    def tearDown(self):
        self._tmp.cleanup()

    def test_fila_normal_se_acepta(self):
        r = lote(self.dir, "nombre,email,telefono\nMarta Ruiz,marta.ruiz@example.invalid,600000010\n")
        informe = importar(r, self.base)
        self.assertEqual(informe["filas"], [(2, "ACEPTADO", "Marta Ruiz")])
        self.assertEqual((informe["antes"], informe["despues"]), (0, 1))

    def test_email_solo_espacios_se_rechaza(self):
        r = lote(self.dir, "nombre,email,telefono\nPablo Sanz,   ,600000011\n")
        informe = importar(r, self.base)
        self.assertEqual(informe["filas"], [(2, "RECHAZADO", "falta email")])
        self.assertEqual((informe["antes"], informe["despues"]), (0, 0))
        self.assertFalse(self.base.exists())  # sin filas nuevas no se crea la base


if __name__ == "__main__":
    unittest.main(verbosity=2)
