"""Bucles:

Crea un programa que imprima los números del 1 al 10 utilizando un bucle for.
Luego, modifica el programa para que imprima solo los números pares.
También puedes probar con un bucle while para realizar una tarea repetitiva hasta que se cumpla una condición.
Este ejercicio te permitirá practicar el uso de bucles en Python y comprender cómo iterar sobre conjuntos de datos."""


for i in range (1,11):
    if i % 2 == 0:
        print(i)
    else:
        pass
    

i = 1  # Inicializamos el contador i en 1

while i <= 10:  # Mientras i sea menor o igual a 10
    if i % 2 == 0:  # Si i es par (el resto de la división entre 2 es 0)
        print(i)  # Imprimimos i
    i += 1  # Incrementamos i en 1 para la siguiente iteración