# Inmersión Técnica: Simulador de Bingo

Este documento explica la arquitectura interna y la lógica del Simulador de Bingo.

## Descripción General de la Arquitectura

El proyecto sigue una estructura modular para separar responsabilidades:

- `main.py`: El punto de entrada. Gestiona el flujo de alto nivel (Bienvenida -> Generación -> Juego).
- `src/cartones.py`: Contiene la clase `CartonBingo`, que es el modelo de datos para un solo cartón de bingo.
- `src/generador.py`: Maneja la creación de archivos de cartones usando el módulo `random` de Python.
- `src/juego.py`: Implementa el ciclo de juego interactivo y la lógica de detección de ganadores.
- `src/excepciones.py`: Define la jerarquía de excepciones personalizadas (`BingoError`, `FormatoCartonInvalidError`, `PermisoCarpetaError`).

## Componentes Principales

### 1. Modelo de Cartón de Bingo (`CartonBingo`)
Cada cartón está representado por una matriz de `5x5`.
- **Validación de Integridad**: Al cargar un cartón, se verifica que tenga exactamente 5x5 números válidos. Si falla, se lanza `FormatoCartonInvalidError`.
- **Rastreo de Estado**: Una matriz booleana paralela de `5x5` (`marcados`) rastrea qué números han sido cantados.
- **Espacio Libre**: Por convención, la coordenada central `(2,2)` se inicializa como `True` (pre-marcada).
- **Detección de Ganadores**: La implementación actual requiere que **todo el cartón** esté lleno (`all(all(fila) for fila in self.marcados)`).

### 2. Algoritmo de Generación
El generador utiliza `random.sample` para asegurar que no haya números duplicados dentro de una columna.
- **Manejo de Errores**: Utiliza `PermisoCarpetaError` para gestionar problemas de permisos al crear directorios o escribir archivos.
- **Rangos**:
  - B: 1-15 | I: 16-30 | N: 31-45 | G: 46-60 | O: 61-75
- **Persistencia**: Cada cartón se guarda como un archivo de texto separado por espacios en el directorio `cartolas/`. Un archivo oculto `_seed_*.txt` almacena la semilla utilizada para ese lote.

### 3. Motor de Juego
El motor carga todos los archivos `.txt` de la carpeta `cartolas/` en memoria como objetos `CartonBingo`.
- **Validación de Entrada**: Asegura que solo se procesen enteros entre 1 y 75 y evita entradas duplicadas.
- **Sistema de Difusión**: Cada vez que se ingresa un número, se notifica a todos los cartones cargados a través de `carton.marcar_numero(n)`.

## Decisiones de Diseño

- **Estado Basado en Archivos**: El uso de archivos `.txt` en lugar de una base de datos mantiene el proyecto sin dependencias y fácil de inspeccionar manualmente.
- **Manejo de Errores Especializado**: El uso de una jerarquía de excepciones propia permite una mejor separación entre errores de lógica, de formato y de sistema (E/S).
- **Entrada Manual**: El simulador está diseñado para el juego "manual" donde una fuente externa (como un bombo físico u otra app) proporciona los números.
- **Reproducibilidad Basada en Semillas**: Esencial para la depuración o para juegos "justos" donde todos usan un conjunto conocido de cartones generados.
