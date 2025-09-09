"""Nivel 4: Proyectos
Juego de adivinanzas:

Crea un juego en el que la computadora elige un número aleatorio y el usuario tiene que adivinarlo.
Utiliza bucles y condicionales para controlar el flujo del juego y dar pistas al usuario.
Este proyecto te permitirá aplicar tus conocimientos de Python en un contexto más creativo y divertido."""
import random

lista = [1, 2, 3, 4]
numero = random.choice(lista)
intentos = 0

def adivina_numero():
    global intentos  # Permite modificar la variable global 'intentos'
    while intentos < 5:
        intento = input("Adivina el número (1-4) o escribe 'exit': ")
        if intento.upper() == "EXIT":
            print("¡Adiós!")
            break  # Sale del bucle si el usuario escribe "exit"
        try:
            intento = int(intento)  # Intenta convertir la entrada a un entero
            if intento == numero:
                print(f"¡Adivinaste! El número es {numero}")
                break  # Sale del bucle si el usuario adivina el número
            else:
                print("Incorrecto. Intenta de nuevo.")
                intentos += 1  # Incrementa el contador de intentos
        except ValueError:
            print("Entrada inválida. Debe ser un número o 'exit'.")
    if intentos == 5:
        print(f"Se acabaron los intentos. El número era {numero}")

adivina_numero()  # Llama a la función para iniciar el juego