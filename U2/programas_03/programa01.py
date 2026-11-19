"""
programa01
Escribe un que lea por teclado un número comprendido entre 1 y 10. No se dejara de
pedir el número hasta que no se introduzca correctamente. Controla las posibles
excepciones a la hora de introducir el número por teclado.
"""

try:
    num = 0
    while num < 1 or num > 10:
        num = int(input("Dame un numero entre el 1 y el 10: "))
except TypeError:
    print("El valor introducido no es correcto")
