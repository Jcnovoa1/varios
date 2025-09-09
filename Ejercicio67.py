"Escribir una función que reciba una muestra de números en una lista y retorne su media."

import statistics

def Mostrar_media ():
    lista = []
    while True:
        entrada= input("ingrese numero a ingresar a la muestra y exit para no seguir ingresando y calcular la media de la muestra ingresada ")
        if entrada.lower() == "exit":
            break
        if entrada.isdigit():
            numero_a_ingresar = int(entrada)
            lista.append(numero_a_ingresar)
    media = statistics.mean(lista)
    print("la media es", media)
    


Mostrar_media()
        