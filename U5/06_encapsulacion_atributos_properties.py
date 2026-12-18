class Persona:
    # si igualo algún atributo a algo, debe estar el último
    def __init__(self, nombre, edad, dni, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.__dni = dni

    def saluda(self):
        print(f"Mi nombre es {self.nombre}, mi nacionalidad es {self.nacionalidad}")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad}")

    def cambiar_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

    @property  # decorador
    def dni(self):  # debe tener mismo nombre q el atributo privado
        return self.__dni

    @dni.setter  # como crear un set
    def dni(self, nuevo_dni):
        if len(nuevo_dni) != 9:  # con esto podemos lanzar excepciones
            raise ValueError("El DNI debe tener al menos 9 caracteres")
        self.__dni = nuevo_dni

    def __eq__(self, otra):
        return self.get_dni() == otra.get_dni()

    @property  # se peuden suar con atributos públicos tmb
    def edad(self):  # devuelve la edad de la persona
        return self.__edad  # se tiene que poner siempre en privado para que no de error

    @edad.setter
    def edad(self, nueva_edad):
        if nueva_edad < 0:
            raise ValueError("La edad debe ser mayor que 0")
        self.__edad = nueva_edad


alumna1 = Persona("Ana", 20, "58900900Z", "argentina")
alumna2 = Persona("Ana", 20, "58900900Z", "argentina")

print(alumna1.dni)

alumna1.dni = "78787878C"  # estamos llamando al setetr
print(alumna1.dni)
