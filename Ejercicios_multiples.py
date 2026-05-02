class personaje:
    def __init__ (self,nombre,fuerza,velocidad):
        self.nombre = nombre
        self.fuerza = fuerza
        self.velocidad = velocidad
        
    def __repr__ (self):
        return f"{self.nombre} (fuerza: {self.fuerza},velocidad: {self.velocidad})"
    
    def __add__ (self,otro_pj):
        nuevo_nombre = self.nombre + "-" + otro_pj.nombre
        nueva_fuerza = ((self.fuerza + otro_pj.fuerza)/2)**2
        nueva_velocidad = ((self.velocidad + otro_pj.velocidad)/2)**2
        return personaje(nuevo_nombre,nueva_fuerza,nueva_velocidad)

goku = personaje("goku",100,100)
vegueta = personaje("goku",99,99)

gogueta = goku + vegueta
print(gogueta)    