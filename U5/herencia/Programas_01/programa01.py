class Animal:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}")

    def cumplir_anios(self):
        self.edad = self.edad + 1


def main():
    animal1 = Animal("Kuma", "Tigre", 5)
    animal2 = Animal("Tidy", "Gato", 3)

    animal1.saludar()
    animal2.saludar()

    animal1.nombre = "Maya"

    animal1.saludar()

    # ambos animales cumplen años
    animal1.cumplir_anios()
    animal2.cumplir_anios()


main()
