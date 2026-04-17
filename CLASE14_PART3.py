#polimorfismo con herencia
class Aves:
    def volar(self):
        print('la mayoria de las aves pueden volar, pero algunas no')

class Aguila(Aves):
    def volar(self):
        print('las aguilas pueden volar')
class Gallina(Aves):
    def volar(self):
        print('las gallinas no pueden volar')

obJ_ave = Aves()
obJ_aguila = Aguila()
obJ_gallina=Gallina()
obJ_ave.volar()
obJ_aguila.volar()
obJ_gallina.volar()