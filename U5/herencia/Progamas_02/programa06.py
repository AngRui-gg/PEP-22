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


# ---------- COMPOSICIÓN: las partes de Tiburon ----------
class Corazon:

    def __init__(self, tamaño):
        self.tamaño = tamaño

    def late(self):
        print("Estoy latiendo")


class Branquias:

    def __init__(self, tamaño):
        self.tamaño = tamaño

    def respira(self):
        print("Estoy respirando")


class Tiburon(AnimalMarino):

    def __init__(self, nombre):
        super().__init__(nombre)
        # El Tiburón crea y controla sus partes internas
        self.corazon = Corazon(10)
        self.branquias = Branquias(5)

    def sonido(self):
        print("Los tiburones no emiten sonidos... ¡solo nadan en silencio!")

    def saluda(self):
        print(f"Soy un tiburón llamado {self.nombre}")

    def nadar(self):
        print(f"{self.nombre} está nadando")
        self.corazon.late()
        self.branquias.respira()


# ---------- DEPENDENCIA ----------
class Veterinario:

    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    def revisar(self, animal):
        # Usa al animal solo durante este método, no lo guarda
        print(f"Revisando a {animal.nombre}")


# ---------- AGREGACIÓN ----------
class ReservaNatural:

    def __init__(self, lista_animales):
        # Guarda referencias a objetos creados fuera
        self.lista_animales = lista_animales

    def añadir(self, animal):
        self.lista_animales.append(animal)


def main():
    # Animales creados externamente
    del1 = Delfin("Lilo")
    tib1 = Tiburon("Pepe")
    tib2 = Tiburon("Juan")

    # Dependencia
    print("--- Dependencia ---")
    vet = Veterinario("Marta")
    vet.revisar(del1)
    vet.revisar(tib1)

    # Agregación
    print("\n--- Agregación ---")
    reserva = ReservaNatural([del1])
    reserva.añadir(tib1)
    reserva.añadir(tib2)
    for animal in reserva.lista_animales:
        animal.saluda()

    # Si la reserva desaparece, los animales siguen existiendo
    del reserva
    del1.saluda()

    # Composición
    print("\n--- Composición ---")
    tib1.nadar()
    tib2.nadar()


main()
