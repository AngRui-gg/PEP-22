from abc import ABC, abstractmethod


class AnimalMarino(ABC):

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @abstractmethod
    def sonido(self):
        pass

    @abstractmethod
    def saluda(self):
        pass


class Delfin(AnimalMarino):

    def sonido(self):
        print("Clicks y silbidos")

    def saluda(self):
        print(f"Soy un delfín llamado {self.nombre}")


class Tiburon(AnimalMarino):

    def sonido(self):
        print("Los tiburones no emiten sonidos... ¡solo nadan en silencio!")

    def saluda(self):
        print(f"Soy un tiburón llamado {self.nombre}")


class Manada:

    def __init__(self, lista_animales):
        self.lista_animales = lista_animales
        self.__indice = 0

    def añadir(self, animal):
        self.lista_animales.append(animal)

    def __iter__(self):
        self.__indice = 0
        return self

    def __next__(self):
        if self.__indice < len(self.lista_animales):
            animal = self.lista_animales[self.__indice]
            self.__indice += 1
            return animal
        raise StopIteration


def main():
    manada = Manada([])

    manada.añadir(Delfin("Lilo"))
    manada.añadir(Tiburon("Pepe"))
    manada.añadir(Delfin("Coco"))

    for animal in manada:
        animal.saluda()
        animal.sonido()


main()
