# U5P03-Programas_03. Orientación a objetos
#
# Programa principal de la "batalla de personajes fantásticos":
#   3.1.6. Sistema de combate por turnos: función combate(personaje1, personaje2)
#          - Muestra el inicio del combate.
#          - Mientras ambos personajes estén vivos:
#              * personaje1 ataca a personaje2.
#              * Si personaje2 sigue vivo, personaje2 ataca a personaje1.
#          - Declara un ganador mostrando su vida restante.
#   3.1.7. Simulación y demostración final:
#          - Un Guerrero con un arma.
#          - Un Mago con un diccionario de hechizos.
#          - Invocar a combate(guerrero, mago).

from personajes import Arma, Guerrero, Mago


def combate(personaje1, personaje2):
    print(f"=== Comienza el combate: {personaje1.nombre} vs {personaje2.nombre} ===")
    print(f"{personaje1.nombre}: {personaje1.vida} de vida")
    print(f"{personaje2.nombre}: {personaje2.vida} de vida\n")

    turno = 1
    while personaje1.vivo and personaje2.vivo:
        print(f"--- Turno {turno} ---")
        # Polimorfismo: no sabemos si es Guerrero o Mago
        personaje1.atacar(personaje2)
        if personaje2.vivo:
            personaje2.atacar(personaje1)
        turno += 1

    ganador = personaje1 if personaje1.vivo else personaje2
    print(f"\n¡{ganador.nombre} gana el combate con {ganador.vida} de vida restante!")


def main():
    espada = Arma("Espada larga", 15)
    guerrero = Guerrero("Conan", 100, espada)

    hechizos = {
        "Bola de fuego": 18,
        "Rayo": 22
    }
    mago = Mago("Merlín", 80, hechizos)

    combate(guerrero, mago)


main()
