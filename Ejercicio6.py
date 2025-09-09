"""Escribe un programa en Python que solicite 5 números enteros al usuario. El mismo debe indicar si entre dichos valores hay números duplicados o no, imprimiendo por pantalla “HAY DUPLICADOS” o “SON TODOS DISTINTOS”.
"""

# Solicita los 5 números enteros al usuario
numero1 = int(input("ingresar numero1: "))
numero2 = int(input("ingresar numero2: "))
numero3 = int(input("ingresar numero3: "))
numero4 = int(input("ingresar numero4: "))
numero5 = int(input("ingresar numero5: "))

# Crea una lista con los números ingresados
array = [numero1, numero2, numero3, numero4, numero5]

# Convierte la lista en un conjunto para eliminar duplicados
conjunto = set(array)

# Compara la longitud del conjunto con la longitud de la lista
if len(conjunto) < len(array):
    print("HAY DUPLICADOS")
else:
    print("SON TODOS DISTINTOS")


