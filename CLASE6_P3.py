class Persona:
    edad = 27
    nombre = 'victor'
doctor = Persona()

print('antes era: ', doctor.nombre)
setattr(doctor, 'nombre', 'Hector')
print('ahora se llama: ', doctor.nombre)