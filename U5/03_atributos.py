class Persona:
    # se peuden inicializar los atributos en el constructor
    def __init__(self, nombre, edad, nacionalidad="española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad


alumna = Persona("Ana", 20, "argentina")
alumno = Persona("Pepe", 30)  # al no especificar nacionalidad, es española

print(alumna.nombre)
print(alumno.nombre)

# puedo cambiar los atributos en cualquier momento
alumna.edad = 22
print(alumna.edad)
