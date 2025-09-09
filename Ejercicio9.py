"""Escribir una función que reciba una muestra de números en una lista y retorne su media.
"""

# Solicita los 5 números enteros al usuario
numero1 = int(input("ingresar numero1: "))
numero2 = int(input("ingresar numero2: "))
numero3 = int(input("ingresar numero3: "))
numero4 = int(input("ingresar numero4: "))
numero5 = int(input("ingresar numero5: "))

# Crea una lista con los números ingresados
array = [numero1, numero2, numero3, numero4, numero5]

# Calcular la media
media = sum(array) / len(array)

# Mostrar el resultado
print("La media es:", media)