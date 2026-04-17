class Videojuego:
    # ¡Este es el constructor!
    def __init__(self, titulo_elegido, genero_elegido):
        # Aquí le asignamos los valores iniciales a los atributos
        self.titulo = titulo_elegido
        self.genero = genero_elegido
        self.completado = False  # Atributo por defecto: todos los juegos nacen sin completar

# ¡BAM! Creamos objetos y el constructor recibe los datos al instante
juego1 = Videojuego("Minecraft", "Supervivencia")
juego2 = Videojuego("FIFA", "Deportes")

print(juego1.titulo)  # Imprime: Minecraft
print(juego2.genero)  # Imprime: Deportes