class Animal:

    numero_animales = 0

    def __init__(self, nombre, especie, edad, id_chip, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.__id_chip = id_chip
        self.__peso = peso
        # se llama a numeor con ANIMAL xq es un atributo de clase
        Animal.numero_animales = Animal.numero_animales + 1

    @classmethod
    def contar_animales(cls):
        return cls.numero_animales

    # es un método estático indeoendiente a todo
    @staticmethod
    def es_mayor_de_edad(edad):
        """Devuelve True si el animal se considera adulto (≥ 2 años)."""
        return edad >= 2

    def saludar(self):
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}.")

    def cumplir_anios(self):
        self.edad = self.edad + 1

    @property
    def id_chip(self):
        return self.__id_chip

    @id_chip.setter
    def id_chip(self, nuevo_chip):
        if isinstance(nuevo_chip, str) == False:
            raise TypeError("Debe ser un str")
        if nuevo_chip == "":  # if len(nuevo_chip) == 0
            raise ValueError("El id_chip no puede ser vacío")

        self.__id_chip = nuevo_chip

    @property
    def peso(self):
        return self.__peso

    @peso.setter
    def peso(self, nuevo_peso):
        self.__peso = nuevo_peso

    # eliminar el peso
    @peso.deleter
    def peso(self):
        del self.__peso


def main():
    try:
        animal1 = Animal("Kuma", "Tigre", 5, "A758S", 190)
        animal2 = Animal("Lilo", "Gato", 3, "D963A", 45)
        animal3 = Animal("Pepe", "Perro", 10, "V741C", 15)

        print(Animal.contar_animales())

        Animal.es_mayor_de_edad(animal1.edad)
        Animal.es_mayor_de_edad(123)
    except Exception as e:
        print(e)


main()
