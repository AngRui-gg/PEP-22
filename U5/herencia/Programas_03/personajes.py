# U5P03-Programas_03. Orientación a objetos
#
# Módulo con todas las clases de la "batalla de personajes fantásticos":
#   3.1.1. Clase abstracta Personaje (herencia básica)
#   3.1.2. Clase Arma (composición) y subclase Guerrero
#   3.1.3. Subclase Mago con un diccionario de hechizos
#   3.1.4. Uso de properties en todas las clases
#   3.1.5. Polimorfismo: cada subclase implementa su propio atacar()

import random
from abc import ABC, abstractmethod


class Personaje(ABC):
    """Personaje genérico del juego."""

    def __init__(self, nombre, vida):
        self.__nombre = nombre
        self.__vida = 0
        self.vida = vida  # pasa por el setter, así nunca queda negativa

    @property
    def nombre(self):  # solo lectura
        return self.__nombre

    @property
    def vida(self):  # lectura
        return self.__vida

    @vida.setter
    def vida(self, nueva_vida):  # escritura: nunca negativa
        self.__vida = max(0, nueva_vida)

    @property
    def vivo(self):  # solo lectura
        return self.__vida > 0

    @abstractmethod
    def atacar(self, objetivo):
        pass


class Arma:
    """Arma que lleva un Guerrero (composición)."""

    def __init__(self, nombre, danio):
        self.__nombre = nombre
        self.__danio = danio

    @property
    def nombre(self):
        return self.__nombre

    @property
    def danio(self):
        return self.__danio


class Guerrero(Personaje):

    def __init__(self, nombre, vida, arma):
        super().__init__(nombre, vida)
        self.__arma = arma

    @property
    def arma(self):
        return self.__arma

    def atacar(self, objetivo):
        bonus = random.randint(0, 5)
        danio = self.arma.danio + bonus
        objetivo.vida -= danio
        print(f"{self.nombre} ataca con {self.arma.nombre} a {objetivo.nombre} "
              f"y le causa {danio} de daño (vida restante: {objetivo.vida})")


class Mago(Personaje):

    def __init__(self, nombre, vida, hechizos):
        super().__init__(nombre, vida)
        self.__hechizos = hechizos

    @property
    def hechizos(self):
        return self.__hechizos

    def atacar(self, objetivo):
        nombre_hechizo = random.choice(list(self.hechizos))
        danio = self.hechizos[nombre_hechizo]
        objetivo.vida -= danio
        print(f"{self.nombre} lanza {nombre_hechizo} a {objetivo.nombre} "
              f"y le causa {danio} de daño (vida restante: {objetivo.vida})")
