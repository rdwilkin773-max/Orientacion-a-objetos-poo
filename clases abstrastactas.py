# implementacion
from abc import ABC, abstractclassmethod

class persona(ABC):
    @abstractclassmethod
    def __init__(self,nombre,edad,sexo,actividad):
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.actividad = actividad
    
    @abstractclassmethod    
    def Hacer_actividad(self):
        pass
      
    def presentarese(self):
        print(f"hola me llamo: {self.nombre} y tengo {self.edad} anio")
        
class Estudiante(persona):
    def __init__(self,nombre,edad,sexo,actividad):
        super().__init__(nombre,edad,sexo,actividad)
  
    def Hacer_actividad(self):
        print(f"estoy estudiando: {self.actividad}")
  
wilkin = Estudiante("wilkin","16","baron","programador")
wilkin.Hacer_actividad()