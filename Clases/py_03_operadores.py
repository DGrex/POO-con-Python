class OperadoresEjemplo:
    """Clase Operadores"""
    def ejecutar(self):
        """Función Ejecutar"""
        # =========================
        # OPERADORES ARITMÉTICOS
        # =========================
        print("=== OPERADORES ARITMÉTICOS ===")

        a = 20
        b = 4

        print("Suma:", a + b)
        print("Resta:", a - b)
        print("Multiplicación:", a * b)
        print("División:", a / b)
        print("División entera:", a // b)
        print("Módulo:", a % b)
        print("Potencia:", a ** b)

        # =========================
        # OPERADORES DE COMPARACIÓN
        # =========================
        print("\n=== COMPARACIÓN ===")

        print("a == b:", a == b)
        print("a != b:", a != b)
        print("a > b:", a > b)
        print("a < b:", a < b)
        print("a >= b:", a >= b)
        print("a <= b:", a <= b)

        # =========================
        # OPERADORES LÓGICOS
        # =========================
        print("\n=== LÓGICOS ===")

        x = True
        y = False

        print("x AND y:", x and y)
        print("x OR y:", x or y)
        print("NOT x:", not x)

        # =========================
        # OPERADORES DE IDENTIDAD
        # =========================
        print("\n=== IDENTIDAD ===")

        lista1 = [1, 2, 3]
        lista2 = [1, 2, 3]
        lista3 = lista1

        print("lista1 == lista2:", lista1 == lista2)  # True
        print("lista1 is lista2:", lista1 is lista2)  # False
        print("lista1 is lista3:", lista1 is lista3)  # True

        # =========================
        # OPERADORES DE PERTENENCIA
        # =========================
        print("\n=== PERTENENCIA ===")

        number = [1, 2, 3, 4, 5]

        print("3 in números:", 3 in number)
        print("6 not in números:", 6 not in number)

        # =========================
        # EJERCICIO 1
        # =========================
        print("\n=== EJERCICIO 1 ===")

        a = 2
        b = 1

        x = a + b * 2 % a + (a ** b) // a
        print("Resultado:", x)

        # =========================
        # EJERCICIO 2 (ANÁLISIS)
        # =========================
        print("\n=== EJERCICIO 2 ===")

        a = [1, 2]
        b = [1, 2]
        c = a

        print(a == b)
        print(a is b)
        print(a is c)

objeto_operadores = OperadoresEjemplo()
objeto_operadores.ejecutar()
