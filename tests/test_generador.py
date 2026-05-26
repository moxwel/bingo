import unittest
import os
import shutil
from src.generador import generar_cartones, hay_cartones

class TestGenerador(unittest.TestCase):
    """Pruebas para la lógica de generación de cartones de Bingo."""

    def setUp(self):
        """Configuración previa a cada prueba: define y limpia la carpeta temporal."""
        self.test_folder = "test_cartolas_gen"
        if os.path.exists(self.test_folder):
            shutil.rmtree(self.test_folder)

    def tearDown(self):
        """Limpieza posterior a cada prueba: elimina la carpeta temporal."""
        if os.path.exists(self.test_folder):
            shutil.rmtree(self.test_folder)

    def test_generar_cartones_count(self):
        """Verifica que se genere la cantidad correcta de archivos (cartones + semilla)."""
        n = 3
        seed = 42
        generar_cartones(n, seed, self.test_folder)

        self.assertTrue(os.path.exists(self.test_folder))
        # Se esperan n archivos de cartones y 1 archivo de semilla
        files = [f for f in os.listdir(self.test_folder) if not f.startswith(".")]
        self.assertEqual(len(files), n + 1)

    def test_hay_cartones(self):
        """Verifica que la función hay_cartones detecte correctamente la presencia de archivos."""
        # Inicialmente no debería haber cartones
        self.assertFalse(hay_cartones(self.test_folder))

        # Crear la carpeta y un archivo dummy para simular presencia
        os.makedirs(self.test_folder, exist_ok=True)
        with open(os.path.join(self.test_folder, "dummy.txt"), "w") as f:
            f.write("test")

        self.assertTrue(hay_cartones(self.test_folder))
