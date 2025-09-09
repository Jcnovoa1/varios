"""Escribí un programa que solicite al usuario una letra y, si es una vocal, 
muestre el mensaje “Es vocal”. Verificar si el usuario ingresó un string de más de un carácter y, en ese caso, 
informarle que no se puede procesar el dato."""


ingresar_letra = input("ingresar letra: ")

def condicion():
    if len(ingresar_letra) > 1:
        print("No se puede procesar: Ingresaste más de un carácter.")
    elif ingresar_letra.upper() == "A" or ingresar_letra.upper() == "E" or ingresar_letra.upper() == "I" or ingresar_letra.upper() == "O" or ingresar_letra.upper() == "U":
        print("Es vocal")
    else:
        print("No es vocal")

condicion()

