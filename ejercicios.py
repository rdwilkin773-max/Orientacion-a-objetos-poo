class Estudiante:
    def __init__(self, nombre, edad, grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado

    def estudiar(self):
        print(f"El estudiante {self.nombre} está estudiando...")

# Aquí pides los datos
nombre = input("Dígame su nombre: ")
edad = input("Ahora su edad, por favor: ")
grado = input("Y su grado, ¿cuál es?: ")

# Creamos al verdugo
estudiante1 = Estudiante(nombre, edad, grado)

print(f"""
Datos del Estudiante:
Nombre: {estudiante1.nombre}
Edad: {estudiante1.edad}
Grado: {estudiante1.grado}
""")

# El loop infinito
while True:
    accion = input("Escribe 'estudiar' para darle: ")
    if accion.lower() == "estudiar":
        estudiante1.estudiar()



  
  