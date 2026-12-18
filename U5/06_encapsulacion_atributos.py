class Persona:
    # si igualo algún atributo a algo, debe estar el último
    def __init__(self, nombre, edad, dni, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.__dni = dni  # dos _ para hacerlo privado

    #        self._dni2 = dni2  # protected (solo se ve en su clase)

    def saluda(self):
        print(f"Mi nombre es {self.nombre}, mi nacionalidad es {self.nacionalidad}")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad}")

    def cambiar_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

    def get_dni(self):  # hacer el get apra poder imprimir algo privado
        return self.__dni

    def set_dni(self, nuevo_dni):  # hacer el set apra modificarlo
        self.dni = nuevo_dni

    # podemos reescribir métodos propios de python
    def __eq__(self, otra):
        return self.get_dni() == otra.get_dni()


alumna = Persona("Ana", 20, "58900900Z", "argentina")

# print(alumna.__dni)  # va a dar error
print(alumna._Persona__dni)  # bypass de las normas
print(alumna.get_dni)  # impirmir el get
alumna.set_dni("666666R")  # cambaimos el dni con el set
print(alumna.get_dni)

print(alumna.__dict__)  # me da un diccionario con los atributos del objeto y su valor

# ------------------------------------------------------------------------------------------------------
alumna1 = Persona("Ana", 20, "58900900Z", "argentina")
alumna2 = Persona("Ana", 20, "58900900Z", "argentina")

# false, son objetos diferentes aunque tengan los mismos atributos
# tras modificar el metodo __eq__ es true porque hemos modificado el comportamiento del método
print(alumna1 == alumna2)
