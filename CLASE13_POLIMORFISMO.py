#polimorfismo
class animales:
    def __init__(self, nombre):
        self.nombre = nombre
    def tipo_animal(self):
        pass
class Leon(animales):
 def tipo_animal(self):
    print('animal salvaje')

class Perro(animales):
    def tipo_animal(self):
        print('animal domestico')

nuevo_animal = Leon('simba')
nuevo_animal.tipo_animal()

nuevo_animal2 = Perro('rex')
nuevo_animal2.tipo_animal()