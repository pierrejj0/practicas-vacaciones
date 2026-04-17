#F-STRING
#formart %
#curso =  'python'
#print("tutoriales de % s"%curso)
#nombre = 'victor'
#edad = 25
#print("Hola soy, % s y tengo % s años."%(nombre, edad))
#print('que tal, soy {} y mi edad es {} años.'.format(nombre, edad))
#print(f"hola soy {nombre} y mi edad es {edad} años.")
from EJERCICIO1 import nombre


class estudiante:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad

    def __str__(self):
        return f" hola que tal soy {self.nombre} {self.apellido} {self.edad} años"
nuevo_estudiante = estudiante('victor', 'cruz', 17)
print(f"{nuevo_estudiante}")
