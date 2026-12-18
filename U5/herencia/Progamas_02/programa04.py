class AnimalTerrestre:

    def __init__(self, nombre, edad, peso):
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
        print(f"Soy un animal terrestre llamando {self.__nombre} y tengo{self.__edad}")


class Mamifero(AnimalTerrestre):
    def _init_(self, nombre, edad, peso, gestacion_dias):
        super().saludar(nombre, edad, peso)
        self.__gestacion_dias = gestacion_dias

    @property
    def gestacion_dias(self):
        return self.__gestacion_dias

    @gestacion_dias.setter
    def gestacion_dias(self, nuevo_gestacion_dias):
        self.__gestacion_dias = nuevo_gestacion_dias

    def saludar(self):
        print(
            f"Soy un mamifero llamando {self.nombre}, tengo{self.edad} anos y mi gestacion dura {self.__gestacion_dias}"
        )


class Ave(AnimalTerrestre):
    def main():
        try:
            animal1 = AnimalTerrestre("Hima", 10, 60)
            animal2 = Mamifero("Guah", 2, 20, 300)

            animal1.saludar()
            animal2.saludar()
        except Exception as e:
            print(e)

    main()
