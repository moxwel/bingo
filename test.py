import unittest

if __name__ == "__main__":
    # Crear un cargador de pruebas
    loader = unittest.TestLoader()

    # Descubrir todas las pruebas en la carpeta 'tests'
    suite = loader.discover(start_dir='tests', pattern='test_*.py')

    # Ejecutar las pruebas con un nivel de verbosidad detallado
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Salir con un código de error si alguna prueba falla
    if not result.wasSuccessful():
        exit(1)
