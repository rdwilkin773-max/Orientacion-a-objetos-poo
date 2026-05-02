class Persona:
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

    def hablar(self):
      print("que tal chamo xd ")

class Empleada(Persona):
    def __init__(self, nombre, edad, nacionalidad, trabajo, salario):
        super().__init__(nombre, edad, nacionalidad) # Esto conecta con Persona
        self.trabajo = trabajo
        self.salario = salario

# Aquí solo lo necesario
natalia = Empleada("Natalia", 23, "Venezuela", "programadora", 2000)
natalia.hablar()

