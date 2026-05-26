import os

class CartonBingo:
    def __init__(self, ruta_archivo):
        self.nombre = os.path.basename(ruta_archivo).replace(".txt", "")
        self.matriz = []
        self.marcados = [[False] * 5 for _ in range(5)]

        self._cargar_carton(ruta_archivo)
        self.marcados[2][2] = True

    def _cargar_carton(self, ruta):
        with open(ruta, "r") as f:
            for linea in f:
                self.matriz.append([int(x) for x in linea.split()])

    def marcar_numero(self, numero):
        for f in range(5):
            for c in range(5):
                if self.matriz[f][c] == numero:
                    self.marcados[f][c] = True

    def es_ganador(self):
        # El bingo tradicional se gana completando TODO el cartón
        return all(all(fila) for fila in self.marcados)