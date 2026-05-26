import os
from src.excepciones import FormatoCartonInvalidError

class CartonBingo:
    def __init__(self, ruta_archivo):
        self.nombre = os.path.basename(ruta_archivo).replace(".txt", "")
        self.matriz = []
        self.marcados = [[False] * 5 for _ in range(5)]

        self._cargar_carton(ruta_archivo)
        self.marcados[2][2] = True

    def _cargar_carton(self, ruta):
        try:
            with open(ruta, "r") as f:
                lineas = f.readlines()

            if len(lineas) != 5:
                raise ValueError(f"El archivo debe tener exactamente 5 filas. Encontradas: {len(lineas)}")

            for i, linea in enumerate(lineas):
                numeros = [int(x) for x in linea.split()]
                if len(numeros) != 5:
                    raise ValueError(f"La fila {i+1} debe tener exactamente 5 números. Encontrados: {len(numeros)}")

                self.matriz.append(numeros)
        except (ValueError, TypeError) as e:
            raise FormatoCartonInvalidError(ruta, str(e))
        except Exception as e:
            raise Exception(f"No se pudo leer el archivo '{ruta}': {e}")

    def marcar_numero(self, numero):
        for f in range(5):
            for c in range(5):
                if self.matriz[f][c] == numero:
                    self.marcados[f][c] = True

    def es_ganador(self):
        # El bingo tradicional se gana completando TODO el cartón
        return all(all(fila) for fila in self.marcados)