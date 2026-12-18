class Animal:
    def __init__(self, nombre, especie, edad, id_chip):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.__id_chip = id_chip

    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}.")

    def cumplir_anios(self):
        self.edad = self.edad + 1

    def get_id_chip(self):
        return self.__id_chip

    def set_id_chip(self, nuevo_chip):
        if isinstance(nuevo_chip, str) == False:
            raise TypeError("Debe ser un str")
        if nuevo_chip == "":  # if len(nuevo_chip) == 0
            raise ValueError("El id_chip no puede ser vacío")

        self.__id_chip = nuevo_chip


def main():
    try:
        animal1 = Animal("Kuma", "Tigre", 5, "A758S")
        print(animal1.get_id_chip())  # poner los paréntesis xq es un metodo

        animal1.set_id_chip("DDDDD")
        animal1.saludar()

    except Exception as e:
        print(e)


main()
