"""Pruebas locales. La lectura independiente se comprueba por separado."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image

from generador_qr import crear_contenido, generar_qr


class GeneradorQRTests(unittest.TestCase):
    def test_contenido(self):
        self.assertEqual(crear_contenido("maquina", "M-01"), "maquina:M-01")
        self.assertEqual(crear_contenido("repuesto", "REP-0001"), "repuesto:REP-0001")
        self.assertEqual(crear_contenido("maquina", " M-01 "), "maquina:M-01")
        self.assertNotEqual(
            crear_contenido("maquina", "001"), crear_contenido("repuesto", "001")
        )

    def test_entradas_invalidas_no_crean_archivos(self):
        with TemporaryDirectory() as carpeta:
            destino = Path(carpeta) / "nueva" / "qr.png"
            for tipo, identificador in (("otro", "001"), ("maquina", ""), ("repuesto", "   ")):
                with self.subTest(tipo=tipo, identificador=identificador):
                    with self.assertRaises(ValueError):
                        generar_qr(tipo, identificador, destino)
                    self.assertFalse(destino.parent.exists())

    def test_png_y_regeneracion(self):
        with TemporaryDirectory() as carpeta:
            for tipo, identificador in (("maquina", "M-01"), ("repuesto", "REP-0001")):
                with self.subTest(tipo=tipo):
                    destino = Path(carpeta) / "imagenes" / f"{tipo}.png"
                    generar_qr(tipo, identificador, destino)
                    with Image.open(destino) as imagen:
                        self.assertEqual(imagen.format, "PNG")
                        self.assertGreater(imagen.width, 0)
                        self.assertEqual(imagen.width, imagen.height)
                        imagen.verify()
                    original = destino.read_bytes()
                    generar_qr(tipo, identificador, destino)
                    self.assertEqual(original, destino.read_bytes())


if __name__ == "__main__":
    unittest.main()
