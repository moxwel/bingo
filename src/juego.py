import glob
from src.cartones import CartonBingo

def cargar_cartones(folder_name="cartolas"):
    archivos = glob.glob(f"{folder_name}/cartola_*.txt")
    if not archivos:
        print("[!!!] No se encontraron cartolas. Ejecuta primero el generador.")
        raise FileNotFoundError("No se encontraron cartolas en la carpeta.")

    cartones = [CartonBingo(file) for file in archivos]
    print(f"[OK] Se han cargado {len(cartones)} cartolas al simulador.\n")
    return cartones

def jugar_bingo(folder_name="cartolas"):
    try:
        cartones = cargar_cartones(folder_name)
    except FileNotFoundError:
        raise

    ganadores = []
    numeros_cantados = set()
    while True:
        entrada = input("Ingrese el número cantado (o 'salir'): ").strip()

        if entrada.lower() == 'salir':
            print("    Juego cancelado.")
            break

        if not entrada.isdigit() or not (1 <= int(entrada) <= 75):
            print("    Por favor, ingrese un número válido.")
            continue

        numero = int(entrada)
        if numero in numeros_cantados:
            print("    Ese número ya salió, juegue otro.")
            continue

        numeros_cantados.add(numero)

        for carton in cartones:
            carton.marcar_numero(numero)
            if carton.es_ganador():
                ganadores.append(carton.nombre)

        if ganadores:
            print("\n" + "="*40)
            print(" ¡¡¡ BINGO !!! ")
            print(f"El o los cartones ganadores son: {', '.join(ganadores)}")
            print(f"Números totales cantados ({len(numeros_cantados)}): {sorted(list(numeros_cantados))}")
            print("="*40)
            break