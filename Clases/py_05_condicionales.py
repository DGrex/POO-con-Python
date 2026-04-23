class CondicionalesEjemplo:
    def ejecutar(self):

        # =========================
        # IF SIMPLE
        # =========================
        print("=== IF SIMPLE ===")

        edad = 18

        if edad >= 18:
            print("Es mayor de edad")

        # =========================
        # IF - ELSE
        # =========================
        print("\n=== IF - ELSE ===")

        numero = 15

        if numero % 2 == 0:
            print(f"{numero} es par")
        else:
            print(f"{numero} es impar")

        # =========================
        # IF - ELIF - ELSE
        # =========================
        print("\n=== IF - ELIF - ELSE ===")

        nota = 85

        if nota >= 90:
            print("A")
        elif nota >= 80:
            print("B")
        elif nota >= 70:
            print("C")
        else:
            print("D")

        # =========================
        # OPERADOR TERNARIO
        # =========================
        print("\n=== TERNARIO ===")

        edad = 20
        mensaje = "Mayor de edad" if edad >= 18 else "Menor de edad"
        print(mensaje)

        # =========================
        # CONDICIONALES ANIDADOS
        # =========================
        print("\n=== ANIDADOS ===")

        usuario = "admin"
        password = "123"

        if usuario == "admin":
            if password == "123":
                print("Acceso concedido")
            else:
                print("Contraseña incorrecta")
        else:
            print("Usuario incorrecto")

        # =========================
        # CON OPERADORES LÓGICOS
        # =========================
        print("\n=== OPERADORES LÓGICOS ===")

        edad = 25
        tiene_licencia = True

        if edad >= 18 and tiene_licencia:
            print("Puede conducir")

        # =========================
        # CON 'in'
        # =========================
        print("\n=== OPERADOR IN ===")

        frutas = ["manzana", "pera", "uva"]

        if "manzana" in frutas:
            print("Hay manzanas")

        # =========================
        # CON 'is'
        # =========================
        print("\n=== OPERADOR IS ===")

        valor = None

        if valor is None:
            print("La variable es None")

        # =========================
        # MATCH (PYTHON 3.10+)
        # =========================
        print("\n=== MATCH CASE ===")

        dia = "lunes"

        match dia:
            case "lunes":
                print("Inicio de semana")
            case "viernes":
                print("Fin laboral")
            case _:
                print("Otro día")

        # =========================
        # EJERCICIO 1
        # =========================
        print("\n=== EJERCICIO 1 ===")

        numero = 10

        if numero > 5:
            if numero < 15:
                print("Está entre 5 y 15")

        # =========================
        # EJERCICIO 2
        # =========================
        print("\n=== EJERCICIO 2 ===")

        edad = 16

        if edad >= 18:
            print("Mayor")
        else:
            print("Menor")

        # =========================
        # EJERCICIO 3 (ANÁLISIS)
        # =========================
        print("\n=== EJERCICIO 3 ===")

        x = True
        y = False

        if x or y:
            print("Verdadero")
        else:
            print("Falso")

objeto_condicionales = CondicionalesEjemplo()
objeto_condicionales.ejecutar()
