class AnimalTerrestre:

    def __init__(self, nombre, edad, peso=None):
        self.__nombre = nombre
        self.__edad = edad
        self.__peso = peso

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad

    @property
    def peso(self):
        return self.__peso

    @peso.setter
    def peso(self, nuevo_peso):
        self.__peso = nuevo_peso

    def saludar(self):
        print(
            f"Soy un animal terrestre llamado {self.__nombre} y tengo {self.__edad} años"
        )

    # 1. Representación en texto
    def __str__(self):
        return f"AnimalTerrestre(nombre='{self.nombre}', edad={self.edad}, peso={self.peso})"

    # 2. Comparación (<) por edad
    def __lt__(self, otro):
        return self.edad < otro.edad

    # 3. Suma (+) para combinar dos animales
    def __add__(self, otro):
        nuevo_nombre = f"{self.nombre}-{otro.nombre}"
        nueva_edad = (self.edad + otro.edad) / 2

        if self.peso is not None and otro.peso is not None:
            nuevo_peso = self.peso + otro.peso
        else:
            nuevo_peso = None

        return AnimalTerrestre(nuevo_nombre, nueva_edad, nuevo_peso)


class Mamifero(AnimalTerrestre):

    def __init__(self, nombre, edad, peso=None, gestacion_dias=0):
        super().__init__(nombre, edad, peso)
        self.__gestacion_dias = gestacion_dias

    @property
    def gestacion_dias(self):
        return self.__gestacion_dias

    @gestacion_dias.setter
    def gestacion_dias(self, nuevo_gestacion_dias):
        self.__gestacion_dias = nuevo_gestacion_dias

    def saludar(self):
        print(
            f"Soy un mamífero llamado {self.nombre}, tengo {self.edad} años y mi gestación dura {self.__gestacion_dias} días"
        )

    def __str__(self):
        return f"Mamífero(nombre='{self.nombre}', edad={self.edad}, peso={self.peso})"


class Ave(AnimalTerrestre):

    def __init__(self, nombre, edad, peso=None, puede_volar=True):
        super().__init__(nombre, edad, peso)
        self.__puede_volar = puede_volar

    @property
    def puede_volar(self):
        return self.__puede_volar

    def __str__(self):
        return f"Ave(nombre='{self.nombre}', edad={self.edad}, peso={self.peso})"


def main():
    try:
        animal1 = AnimalTerrestre("Kuma", 5, 120.0)
        animal2 = Mamifero("Balto", 3, 35.5, 63)
        ave1 = Ave("Paco", 2, 1.2, True)

        print(animal1)
        print(animal2)
        print(ave1)

        # Comparación con <
        print(f"¿Es {animal2.nombre} menor que {animal1.nombre}?: {animal2 < animal1}")

        # Suma de dos animales
        animal3 = animal1 + animal2
        print("Animal combinado:", animal3)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
