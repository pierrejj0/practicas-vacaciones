#Encapsulamiento
class Cliente:
    def __init__(self):
        self.__codigo = 4321

    def __cuenta(self):
        print('cuenta en procesamiento')

    def getcodigo(self):
        return self.__codigo

persona = Cliente()
#objeto._nombreclase__nombre atributo
print(persona._Cliente__codigo)
persona._Cliente__cuenta()