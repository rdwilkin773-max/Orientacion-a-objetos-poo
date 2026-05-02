class miClase:
    def __init__(self):
        self._atributo_pribado = "Valor"
        
objeto = miClase()
print(objeto._atributo_pribado)


class Persona:
    def __init__(self,nombre,edad):
        self.__nombre = nombre
        self.__edad = edad
        
    def get_nombre(self):
        return self.__nombre
        
wilkin = Persona("wilkin",16)
nombre = wilkin.get_nombre()
print(nombre)
