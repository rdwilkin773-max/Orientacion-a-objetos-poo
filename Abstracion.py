class Auto_mobil:
    def __init__(self):
        self._estado = "Apagada"

    def encender(self): # Definido sin guion bajo
        self._estado = "encendido"
        print("el auto esta encendido")

    def conducir(self):
        if self._estado == "Apagada":
            self.encender() # Llamado sin guion bajo (coherencia)
        print("Conducir el auto")

# Solución: El nombre de la clase debe ser igual al que definiste arriba
mi_auto = Auto_mobil() 
mi_auto.conducir()
