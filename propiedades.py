def decorador(funcion):
    def funcion_modificada():
        print("Antes de llamar a la funcion")
        funcion()
        print("despues de llamar a la funcion")
    
    return funcion_modificada # Estaba muy a la derecha en tu foto

def saludo():
    print("hellow world")

# Aquí aplicamos la magia
saludo_modificado = decorador(saludo)
saludo_modificado()