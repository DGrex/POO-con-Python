"""Importaciones"""
from typing import List, Tuple, Dict, Set, Any

class VariablesEjemplo:
    """Clase que muestra ejemplos de variables."""

    def mostrar_variables(self) -> None:
        """Función que imprime variables de distintos tipos."""
        entero: int = 10
        flotante: float = 3.14
        cadena: str = "Hello World"
        booleano: bool = True
        nulo = None

        lista: List[Any] = [1, 2, 3, "python", True]
        tupla: Tuple[str, str, float] = ("1", "hello", 3.14)
        diccionario: Dict[str, Any] = {
            "nombre": "Juan",
            "edad": 25,
            "activo": True
        }
        conjunto: Set[int] = {1, 2, 3, 4, 5}

        print("=== TIPOS DE DATOS SIMPLES ===")
        print(f"entero: {entero}")
        print(f"flotante: {flotante}")
        print(f"cadena: {cadena}")
        print(f"primer carácter de cadena: {cadena[0]}")
        print(f"rango de cadena [0:5]: {cadena[0:5]}")
        print(f"booleano: {booleano}")
        print(f"nulo: {nulo}")

        print("\n=== TIPOS DE DATOS COMPLEJOS ===")
        print(f"lista completa: {lista}")
        print(f"elemento en posición 2 de la lista: {lista[2]}")
        print(f"rango de lista [1:4]: {lista[1:4]}")

        print(f"tupla completa: {tupla}")
        print(f"primer elemento de la tupla: {tupla[0]}")
        print(f"últimos elementos de la tupla: {tupla[1:]}")

        print(f"diccionario completo: {diccionario}")
        print(f"valor de la clave 'nombre': {diccionario['nombre']}")
        print(f"claves del diccionario: {list(diccionario.keys())}")
        print(f"valores del diccionario: {list(diccionario.values())}")

        print(f"conjunto completo: {conjunto}")

    def mini_reto(self) -> None:
        """Función Mini-reto: imprime ejemplos de slicing y acceso a estructuras."""
        nombre: str = "Denis"
        lenguajes: List[str] = ["Python", "Java"]
        notas: Dict[str, int] = {
            "Matemáticas": 10,
            "Programación": 10
        }

        print(nombre[0])          # Primer carácter
        print(lenguajes[-1])      # Último elemento
        print(notas["Matemáticas"])  # Valor por clave


# Ejecución
objeto_variables = VariablesEjemplo()
objeto_variables.mostrar_variables()
objeto_variables.mini_reto()
