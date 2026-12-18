class Persona:
    # se peuden inicializar los atributos en el constructor
    # atributos de instancia, es del objeto
    def __init__(self, nombre, edad, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

    def saluda(self):  # siempre que llamemos un método, hay que añdirle el self
        print(f"Mi nombre es {self.nombre}, mi nacionalidad es {self.nacionalidad}")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad}")

    def cambiar_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad


alumna = Persona("Ana", 20, "argentina")
alumno = Persona("Pepe", 30)  # al no especificar nacionalidad, es española

alumno.saluda()
alumno.cambiar_nacionalidad("alemana")
alumno.saluda()
