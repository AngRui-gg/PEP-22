"""
programa02
Escribe un programa que pida un número y muestre una lista de
números desde 1 al número. Se debe controlar que el número no se
menor que 1 ni mayor que 10, si es así se pedirá que si introduzca
de nuevo, y así hasta que se introduzca el número correcto.
Controla las posibles excepciones a la hora de introducir el
número por teclado.
"""

try:
    num = int(input("Dame un número: "))
    i = 0
    while i < num:
        print(i)
        i = i + 1
except TypeError:
    print("El valor introducido no es correcto")
