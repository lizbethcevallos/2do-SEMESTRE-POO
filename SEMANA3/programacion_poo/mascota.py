# Clase que representa una mascota

class Mascota:
# Constructor: guarda los datos de cada mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

# Método para mostrar los datos de la mascota
    def mostrar_informacion(self):
        print("\n--- Información de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

# Metodo para mostrar el sonido de la mascota
    def hacer_sonido(self):
        print("La mascota hace un sonido.")

