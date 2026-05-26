import unittest
import os
import shutil
from src.cartones import CartonBingo
from src.excepciones import FormatoCartonInvalidError

class TestCartonBingo(unittest.TestCase):
    """Pruebas para la clase CartonBingo y su lógica interna."""

    def setUp(self):
        """Prepara un entorno de prueba creando una carpeta y una ruta de archivo."""
        self.test_folder = "test_cartolas_carton"
        os.makedirs(self.test_folder, exist_ok=True)
        self.file_path = os.path.join(self.test_folder, "cartola_test.txt")

    def tearDown(self):
        """Limpia el entorno de prueba eliminando la carpeta temporal."""
        if os.path.exists(self.test_folder):
            shutil.rmtree(self.test_folder)

    def test_load_and_mark(self):
        """Verifica que el cartón se cargue correctamente y los números se marquen."""
        # Crear un archivo de cartón de prueba
        with open(self.file_path, "w") as f:
            f.write("1 16 31 46 61\n2 17 32 47 62\n3 18 33 48 63\n4 19 34 49 64\n5 20 35 50 65\n")

        carton = CartonBingo(self.file_path)

        # Verificar que los números se hayan cargado correctamente
        self.assertEqual(carton.matriz[0][0], 1)
        self.assertEqual(carton.matriz[4][4], 65)
        self.assertEqual(carton.matriz[2][2], 33)
        self.assertEqual(carton.nombre, "cartola_test")

        # El centro (2,2) siempre debe estar marcado por defecto (espacio libre)
        self.assertTrue(carton.marcados[2][2])

        # Marcar el número 1 y verificar que se actualice el estado
        self.assertFalse(carton.marcados[0][0])  # Antes de marcar, no deberia estar marcado
        carton.marcar_numero(1)
        self.assertTrue(carton.marcados[0][0])

    def test_winner_logic(self):
        """Verifica que la lógica de detección de ganador funcione (cartón lleno)."""
        # Crear un cartón de prueba simple
        with open(self.file_path, "w") as f:
            for i in range(5):
                f.write(" ".join([str(i*5 + j + 1) for j in range(5)]) + "\n")

        carton = CartonBingo(self.file_path)

        # Marcar todos los números del cartón excepto el centro (que ya viene marcado)
        for i in range(5):
            for j in range(5):
                if not (i == 2 and j == 2):
                    carton.marcar_numero(carton.matriz[i][j])

        # Después de marcar todo, el cartón debe ser ganador
        self.assertTrue(carton.es_ganador())

    def test_invalid_file_format(self):
        """Verifica que se lance una excepción si el archivo tiene un formato inválido."""
        # Caso 1: Menos filas de las esperadas
        with open(self.file_path, "w") as f:
            f.write("1 2 3 4 5\n")
        
        with self.assertRaises(FormatoCartonInvalidError):
            CartonBingo(self.file_path)

        # Caso 2: Menos columnas en una fila
        with open(self.file_path, "w") as f:
            for _ in range(5):
                f.write("1 2 3 4\n")
        
        with self.assertRaises(FormatoCartonInvalidError):
            CartonBingo(self.file_path)

        # Caso 3: Contenido no numérico
        with open(self.file_path, "w") as f:
            for _ in range(5):
                f.write("1 2 X 4 5\n")
        
        with self.assertRaises(FormatoCartonInvalidError):
            CartonBingo(self.file_path)
