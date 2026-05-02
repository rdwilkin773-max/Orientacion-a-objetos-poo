#creando una fabrica de telefonos 
class Celular:
    def __init__(self,marca ,modelo, camara):
      self.marca = marca
      self.modelo = modelo
      self.camara = camara 

#definiendo la funsion de mis telefonos xd
    def llamar(self):
      print(f'estas asiendo un llamado desde un : {self.modelo}')
  
    def cortar(self):
      print(f'cortaste la llamada desde tu :{self.modelo}')

celular1 = Celular("samsong","s23","48MP")
celular2 = Celular("Apple","15Pro Max","29MP")

celular2.llamar()


  
