class persona:
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad = edad 
        
        # me muewtra el resultado como le indico 
    def __str__(self):
        return f'persona(nombre={self.nombre} edad={self.edad})'
        
  