class Rectangulo:
    # podemos declarar un atributo de clase (igual para todos)
    lados = 4

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def mostrar_info(self):
        print(f"Rectangulo con base {self.base} y altura {self.altura}")


rectangulo1 = Rectangulo(4, 5)
rectangulo2 = Rectangulo(6, 3)

print(rectangulo1.area())
print(rectangulo2.area())

print(Rectangulo.lados)
print(rectangulo1.lados)

Rectangulo.lados = 12  # cambiarlo así no mola, es solo un ejemplo
print(Rectangulo.lados)
print(rectangulo1.lados)
