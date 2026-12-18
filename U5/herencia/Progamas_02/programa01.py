from abc import ABC, abstractmethod


class AnimalMarino(ABC):  # ABC es Abstract Base Class

    @abstractmethod
    def __init__(self, nombre):
        self.__nombre = nombre

    @property  # get
    def nombre(self):
        return self.__nombre

    @nombre.setter  # set
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @abstractmethod
    def sonido():
        print("Insertar ruido")

    @abstractmethod
    def saluda(self):
        print(f"Hola, soy {self.__nombre}")


class Delfin(AnimalMarino):
    def _init_(self, nombre):
        super().saludar(nombre)

    @abstractmethod
    def sonido():
        print("Clicks y silbidos")

    @abstractmethod
    def saluda(self):
        print(f"Soy un delfín llamado {self.nombre}")


class Tiburon(AnimalMarino):
    @abstractmethod
    def sonido():
        print("No tienen un sonido audible característico")

    @abstractmethod
    def saluda(self):
        print(f"Soy un tiburón llamado {self.nombre}")


def main():
    try:
        del1 = Delfin("Lilo")
        del2 = Delfin("Coco")
        tib1 = Tiburon("Pepe")
        tib2 = Tiburon("Juan")

        # Lista con todos los animales
        animales = [del1, del2, tib1, tib2]

        # Recorrido de la lista
        for animal in animales:
            animal.saluda()
            animal.sonido()

    except Exception as e:
        print(e)


main()
