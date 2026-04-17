class Persona:
    edad = 27
    nombre = 'victor'
doctor = Persona()

print('La edad es:' ,doctor.edad)
print('la edad es: ', getattr(doctor, 'edad'))#de manera directa, sin necesidad de ingresar directamente al atributo