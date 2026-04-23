"""Clase Saludar."""
class Saludar:  # pylint: disable=missing-class-docstring
    def __init__(self, nombre:str) -> None:
        """Este es el constructor."""
        self.nombre = nombre
    def saludar(self) -> None:
        """Función Saludar"""
        print(f"Iniciando sistema para {self.nombre}")

# instancia de la clase
saludar = Saludar("Denis")
saludar.saludar()
