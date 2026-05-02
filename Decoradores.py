def decorador(funcion):
    def funcion_modificada():
        print("Antes de llaamar a la funcion")
        funcion()
        print("despues de llamar ala funcion")
    return funcion_modificada
        
#def saludo():
 #   print("hellow world")
    
#saludo_modificado = decorador(saludo) 
#saludo_modificado()

@decorador
def saludo():
    print("hellow world")
saludo()    
