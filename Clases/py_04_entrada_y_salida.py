class EntradaSalidaEjemplo:
    """Clase Entrada y Salida"""
    def ejecutar(self):
        """Método ejecutar"""
        # =========================
        # SALIDA CON PRINT
        # =========================
        print("=== SALIDA ===")

        nombre = "Ana"
        edad = 25
        altura = 1.75

        print("Hola Mundo")
        print("Nombre:", nombre, "Edad:", edad)

        # format clásico
        print(f"Mi nombre es {nombre} y tengo {edad} años")

        # f-string (recomendado)
        print(f"Mi nombre es {nombre} y mido {altura:.2f} metros")

        # separador y fin
        print("Python", "Java", "C++", sep=" -> ", end="!\n")

        # =========================
        # ENTRADA CON INPUT
        # =========================
        print("\n=== ENTRADA ===")

        nombre_input = input("Ingrese su nombre: ")
        edad_input = int(input("Ingrese su edad: "))
        altura_input = float(input("Ingrese su altura: "))

        print("\nDatos ingresados:")
        print(f"Nombre: {nombre_input}")
        print(f"Edad: {edad_input}")
        print(f"Altura: {altura_input}")

        # =========================
        # EJERCICIO 1 (ERROR)
        # =========================
        print("\n=== EJERCICIO 1 ===")

        numero = input("Ingrese un número: ")
        print(numero + "5")  # concatenación

        # =========================
        # EJERCICIO 2 (CORREGIDO)
        # =========================
        print("\n=== EJERCICIO 2 ===")

        numero = int(input("Ingrese un número: "))
        print(numero + 5)

        # =========================
        # EJERCICIO 3 (ANÁLISIS)
        # =========================
        print("\n=== EJERCICIO 3 ===")

        valor = input("Ingrese algo: ")
        print(type(valor))

objeto_entrada = EntradaSalidaEjemplo()
objeto_entrada.ejecutar()
