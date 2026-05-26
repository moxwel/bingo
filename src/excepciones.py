class BingoError(Exception):
    """Clase base para excepciones en el Simulador de Bingo."""
    pass

class FormatoCartonInvalidError(BingoError):
    """Excepción lanzada cuando un archivo de cartón no tiene el formato esperado."""
    def __init__(self, ruta, mensaje):
        self.ruta = ruta
        self.mensaje = mensaje
        super().__init__(f"Error de formato en el cartón '{ruta}': {mensaje}")

class PermisoCarpetaError(BingoError):
    """Excepción lanzada cuando hay problemas de permisos con las carpetas o archivos."""
    def __init__(self, carpeta, accion):
        self.carpeta = carpeta
        self.accion = accion
        super().__init__(f"Error de permisos: No se puede {accion} en '{carpeta}'.")
