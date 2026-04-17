#HERENCIA MULTIPLE
class Telefono:
    def __init__(self):
        pass
    def llamar(self):
        print("Llamando...")
    def ocupado(self):
        print("Occupado...")
class Camara:
    def __init__(self):
        pass
    def fotografia(self):
        print("tomando fotos...")

class Reproduccion:
    def __init__(self):
        pass
    def reproducciondemusica(self):
        print("Reproduciendo musica...")
    def reproducirvideo(self):
        print("Reproduciendo video...")

class smartphone(Telefono, Camara, Reproduccion):
    def __del__(self): #limpiar recursos
        print("Telefono Apagado")

movil = smartphone()
#print(dir(movil))
print(movil.fotografia())
print(movil.llamar())