"""Escribir una función que reciba una muestra de números en una lista y devuelva otra lista con sus cuadrados.
"""


def Mostrar_lista_cuadrados ():
    lista_cuadrados = []
    while True:
        entrada= input("ingrese numero a ingresar a la muestra y exit para no seguir ingresando  ")
        if entrada.lower() == "exit":
            break
        if entrada.isdigit():
            numero_a_ingresar = int(entrada)
            numero_al_cuadrado = numero_a_ingresar ** 2
            lista_cuadrados.append(numero_al_cuadrado)
    print("la lista de cuadrados es", lista_cuadrados)
    


Mostrar_lista_cuadrados()