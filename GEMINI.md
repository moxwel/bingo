# Bingo Simulator

A simple Python-based Bingo simulator that allows generating bingo cards and playing games by manually inputting drawn numbers.

## Project Overview

- **Purpose**: Simulate a Bingo game including card generation and manual number tracking.
- **Technologies**: Python 3.x (Standard library).
- **Architecture**:
    - `main.py`: Entry point for the application. Handles user input for generation and starts the game.
    - `src/`:
        - `generador.py`: Logic for generating Bingo cards based on a seed.
        - `juego.py`: Main game loop, handling number input and winner detection.
        - `cartones.py`: `CartonBingo` class representing a bingo card and its state.
        - `excepciones.py`: Custom exception hierarchy (`BingoError`, `FormatoCartonInvalidError`, `PermisoCarpetaError`).

## Building and Running

### Prerequisites
- Python 3.x installed.

### Running Tests
To execute all unit tests, run:
```bash
python3 test.py
```

### Development
- **Card Generation**: Cards are saved as `.txt` files in the `cartolas/` directory (created automatically).
- **Game Logic**: The game expects numbers between 1 and 75. A winner is declared when a card is completely filled.
- **Testing**: Unit tests are located in the `tests/` directory and follow the `unittest` framework.

## Development Conventions

- **File Structure**: 
    - `src/`: Core logic.
    - `tests/`: Modular unit tests.
- **Data Storage**: Generated cards are stored in a local directory (`cartolas/`).
- **Naming**: Follows standard Python naming conventions (`snake_case` for functions/variables, `PascalCase` for classes).
- **Testing Standard**: Every core feature should have a corresponding test in `tests/test_<feature>.py`. Use `test.py` as the main entry point for CI/CD or manual verification.
- **Error Handling**: Use custom exceptions from `src/excepciones.py` for domain-specific errors (Format, Permissions, etc.).
