# Simulador de Bingo

Una herramienta ligera de línea de comandos basada en Python para generar cartones de Bingo y simular un juego completo.

## Características

- **Generación Aleatoria de Cartones**: Genera cualquier cantidad de cartones de Bingo únicos (5x5) basados en una semilla específica o una aleatoria.
- **Rangos Oficiales**: Los números se generan siguiendo las reglas tradicionales del Bingo:
  - **B**: 1-15
  - **I**: 16-30
  - **N**: 31-45 (con un espacio libre en el centro)
  - **G**: 46-60
  - **O**: 61-75
- **Ciclo de Juego Interactivo**: Ingresa manualmente los números cantados y deja que el sistema rastree tus cartones y anuncie a los ganadores.
- **Persistencia**: Los cartones se guardan como archivos de texto para su revisión posterior o reutilización.
- **Robustez**: Validación estricta de formato de cartones y manejo avanzado de errores de permisos.

## Instalación

Asegúrate de tener Python 3.x instalado. No se requieren dependencias externas.

1. Clona o descarga este repositorio.
2. Abre una terminal en el directorio del proyecto.

## Cómo usar

### 1. Ejecutar el Simulador
```bash
python3 main.py
```

### 2. Generar Cartones
Si no se encuentran cartones en la carpeta `cartolas/`, el programa solicitará:
- Una **Semilla** (opcional): Usa la misma semilla para reproducir exactamente los mismos cartones.
- **Cantidad**: Cuántos cartones deseas generar.

### 3. Jugar
Una vez que los cartones están cargados, comienza el juego. Simplemente escribe el número que se vaya cantando.
- Para salir del juego en cualquier momento, escribe `salir`.
- Cuando un cartón se completa totalmente, el programa anunciará **¡¡¡ BINGO !!!** y listará los nombres de los cartones ganadores.

## Ejecutar Pruebas
Para verificar la lógica del sistema:
```bash
python3 test.py
```

## TODO

- **Patrones de Victoria**: Implementar soporte para líneas, diagonales o cuatro esquinas.
- **Cantor Automático**: Añadir un modo donde la computadora extraiga números aleatorios automáticamente.
- **Proximas victorias**: Implementar una función para anunciar qué cartones están a punto de ganar.
- **Logging**: Añadir un sistema de logging para registrar el progreso del juego y los resultados.
