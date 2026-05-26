from src.generador import generar_cartones, hay_cartones
from src.juego import jugar_bingo
import random

def main():
    carpeta_cartones = "cartolas"

    if not hay_cartones(carpeta_cartones):
        print(f"No se encontraron cartones en la carpeta {carpeta_cartones}.")

        s = int(input(">>> Ingrese una semilla (o deje vacío para aleatorio): ").strip() or 0)
        if s == 0:
            print("    Generando semilla aleatoria...")
            s = random.randint(0, 1000000)
        random.seed(s)
        print(f"    Semilla seleccionada: {s}")

        while True:
            try:
                n = int(input(">>> ¿Cuántos cartones deseas generar?: "))
                if n <= 0:
                    print("    Por favor, ingrese un número positivo.")
                    continue
                break
            except ValueError:
                print("    Entrada no válida. Por favor, ingrese un número entero.")

        generar_cartones(n, s, carpeta_cartones)

        print(f"    {n} cartones generados en la carpeta '{carpeta_cartones}' con semilla {s}.\n")

    try:
        jugar_bingo(carpeta_cartones)
    except FileNotFoundError:
        print("Error: No se encontraron cartones para jugar.")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    try:
        print("=== Simulador de Bingo | By: moxwel ===\n")
        main()
    except KeyboardInterrupt:
        print("\nJuego interrumpido por el usuario.")
        exit(1)
    except Exception as e:
        print(f"Error inesperado: {e}")
        exit(1)
