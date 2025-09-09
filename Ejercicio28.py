"""
Escribí un programa que permita saber si un año es bisiesto. 
Para que un año sea bisiesto debe ser divisible por 4 y 
no debe ser divisible por 100, excepto que también sea divisible por 400."""


def control():
    try:
        ano = int(input("Ingresa el año: "))  # Convierte la entrada a entero
        if (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0:
            print("Es bisiesto")
        else:
            print("No es bisiesto")
    except ValueError:
        print("Entrada inválida. Debe ingresar un número entero.")

control()