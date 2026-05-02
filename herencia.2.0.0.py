class Persona:
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

class Artista:
    def __init__(self, habilidad):
        self.habilidad = habilidad

class EmpleadaArtista(Persona, Artista):
    def __init__(self, nombre, edad, nacionalidad, habilidad, empleo, salario):
        Persona.__init__(self, nombre, edad, nacionalidad)
        Artista.__init__(self, habilidad)
        self.empleo = empleo
        self.salario = salario

    def presentarse(self):
        # Usamos self porque ya heredaste la habilidad
        return f"Hola, me presento me llamo: {self.nombre} tengo: {self.edad} soy de: {self.nacionalidad}"
print(f"y uno de mis abilidades es: {self.habilidad} trabajo como: {self.empleo} en una empresa muy grande")

# Ojo: puse comas entre los datos
natalia = EmpleadaArtista("Natalia", 23, "Venezuela", "programar", "programadora", 2000)
print(natalia.presentarse())




