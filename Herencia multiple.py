#MRO.PY 
class Persona: 
    def __init__(self,nombre,edad,nacionalidad): 
      self.nombre = nombre 
      self.edad = edad
      self.nacionalidad = nacionalidad
    
    def hablar(self):
        print("hola estoy hablando un poco")
      
class Artista:
    def __init__(self,habilidad):
        self.habilidad = habilidad
    
    def mostrar_habilidad(self):
        return f"mi habilidad es: {self.habilidad}"
      
class empleado_Artista(persona,Artista):
    def __init__(self,nombre,edad,nacionalidad,habilidad,empresa,salario):
        persona.__init__(self,nombre,edad,nacionalidad)
        Artista.__init__(self,habilidad)
        self.salario = salariio
        self.empresa = empresa
      
      def prensentarse(self):
          print(f'hola, soy: {self.nombre} {self.mostrarhabilidad()} 
          trabajo en {self.empresa}')
          
          
natalia = Artista()          