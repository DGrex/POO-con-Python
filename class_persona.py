class Persona:
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad = edad
    
    def saludar (self):
        return f"Hola, Soy {self.nombre}"


persona = Persona("Denis",22)

print(persona.saludar())
