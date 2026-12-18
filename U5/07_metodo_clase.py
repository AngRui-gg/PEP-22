# metodos de clase
class Rectangulo:
    # podemos declarar un atributo de clase (igual para todos)
    lados = 4
    rectangulos = 0

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        Rectangulo.rectangulos += 1  # un contador del atributo de clase

    def area(self):
        return self.base * self.altura

    def mostrar_info(self):
        print(f"Rectangulo con base {self.base} y altura {self.altura}")

    @classmethod  # especificar q es un metodo de clase con un property de classmethod
    def contar_rectangulos(cls):  # hace referencia a una clase con (cls)
        return cls.rectangulos


rectangulo1 = Rectangulo(4, 5)
rectangulo2 = Rectangulo(6, 3)
rectangulo2 = Rectangulo(6, 3)

print(Rectangulo.lados)  # común a todos los objetos de la clase
print(Rectangulo.contar_rectangulos())
