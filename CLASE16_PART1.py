#metodo super() usado en la herencia multiple, dando importancia a la clase hijo
class Mamifero:
    def __init__(self, nombre):
        print(nombre, 'es un animal de sangre caliente')

class Leon(Mamifero):
        def __init__(self):
            print('el leon es un animal de cuatro patas')
            super().__init__('simba')

nuevo_leon =Leon()