class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DEL PERRO =====")
        print(f"Nombre  : {self.nombre}")
        print(f"Especie  : {self.especie}")
        print(f"Edad: {self.edad}")

    def prestar(self):
        print(f"la mascota '{self.nombre}' ha sido prestado.")
        