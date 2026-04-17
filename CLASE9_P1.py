#herencia ejemplo práctico

class Calculadora: #clase
    def __init__(self, numero):#constructor
        self.n = numero#atributo
        self.datos = [0 for i in range(numero)]#bucle for

    def ingresardato(self):
        self.datos =  [int(input('Ingresar datos '+str(i+1)+ ' = '))for i in range(self.n)]

class op_basicas(Calculadora):
    def __init__(self):
        Calculadora.__init__(self, 2)


    def suma(self):
        a,b = self.datos
        s =  a + b
        print('El resultado es: ', s)


    def resta(self):
        a,b = self.datos
        r=  a - b
        print('El resultado es: ', r)


    def multi(self):
        a,b = self.datos
        m=  a * b
        print('El resultado es: ', m)

    def div(self):
        a,b = self.datos
        d=  a / b
        print('El resultado es: ', d)

class raiz(Calculadora):
    def __init__(self):
        Calculadora.__init__(self, 1)

    def cuadrada(self):
        import math
        a, = self.datos
        print('El resultado es: ', math.sqrt(a))

#ejemplo = op_basicas()
#print(ejemplo.ingresardato())
#print(ejemplo.resta())
#ejemplo = raiz()
#print(ejemplo.ingresardato())
#print(ejemplo.cuadrada())

objeto = op_basicas()
#print(isinstance(objeto, raiz))
print(issubclass(raiz, Calculadora))
