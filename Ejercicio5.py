"""Escribe un programa en Python que solicite al usuario 5 números enteros. Luego imprimir el máximo y el mínimo de los valores ingresados. El programa deberá permitir el ingreso de valores iguales.
"""

numero1 = int(input("ingresar numero1 "))
numero2 = int(input("ingresar numero2 "))
numero3 = int(input("ingresar numero3 "))
numero4 = int(input("ingresar numero4 "))
numero5 = int(input("ingresar numero5 "))

array = [numero1,numero2,numero3,numero4,numero5]

minimo = min(array)
maximo = max(array)

print("el numero minimo es " + str(minimo))
print("el numero maximo es " + str(maximo))