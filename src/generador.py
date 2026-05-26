import random
import os

def generar_cartones(n, seed, folder_name="cartolas"):
    os.makedirs(folder_name, exist_ok=True)

    rangos = [
        range(1, 16),   # B
        range(16, 31),  # I
        range(31, 47),  # N
        range(46, 61),  # G
        range(61, 76)   # O
    ]

    for i in range(1, n + 1):
        carton = []
        for col_rango in rangos:
            columna = random.sample(col_rango, 5)
            carton.append(columna)

        carton[2][2] = 0

        with open(f"{folder_name}/cartola_{i}.txt", "w") as f:
            for fila in range(5):
                linea = [str(carton[col][fila]) for col in range(5)]
                f.write(" ".join(linea) + "\n")

        with open(f"{folder_name}/_seed_{str(seed)}.txt", "w") as f:
            f.write(str(seed))

def hay_cartones(folder_name="cartolas"):
    return os.path.exists(f"{folder_name}") and len(os.listdir(f"{folder_name}")) > 0