class Persona:  # creo la clase vacía
    pass


persona = Persona()  # creo un objeto de tipo persona


print(type(persona))  # la imprimo, pero como está vacía no imprime nada

print(isinstance(persona, Persona))
print(isinstance(persona, object))
