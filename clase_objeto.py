#clase
class Auto:
    marca = ""
    modelo = 2004
    placa = ""

taxi = Auto()
print(taxi.modelo)


# --- ESTO ES LA CLASE ---
# Solo define QUÉ tendrá el celular, pero no existe todavía.
class SamsungA56:
    modelo = "A56"
    camara = "50MP"

    def llamar(self):
        print("Llamando...")


# --- ESTO ES EL OBJETO ---
# Aquí nace "TU" celular. Python reserva memoria para él.
mi_celular = SamsungA56()

# Podemos tener otro objeto diferente usando la misma clase
celular_de_tu_amigo = SamsungA56()