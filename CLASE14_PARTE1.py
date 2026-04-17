#polimorfismo por funcion
class Tomate:
    def tipo(self):
        print('vegetal')
    def color(self):
        print('rojo')
class manzana:
    def tipo(self):
        print('fruta')
    def color(self):
        print('verde')

def funcion(objeto):
    objeto.tipo()
    objeto.color()
nuevo_tomate = Tomate()
funcion(nuevo_tomate)

nueva_manzana = manzana()
funcion(nueva_manzana)