# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Creamos dos objetos de la clase Mascota
mascota1 = Mascota("Hugo", "Gato", 1)
mascota2 = Mascota("Topi", "Perro", 3)

# Mostramos la información y el sonido de cada mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()

