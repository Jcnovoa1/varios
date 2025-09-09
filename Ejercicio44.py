"""Parámetros y argumentos:

Modifica la función anterior para que acepte un número variable de argumentos.
Utiliza argumentos predeterminados y argumentos de palabras clave.
Este ejercicio te permitirá comprender cómo funcionan los parámetros y 
argumentos en Python y cómo pasar diferentes tipos de información a las funciones."""

"""def sumar(a, b):
    return a + b"""



def sumar(*args, factor=1, **kwargs):
    """
    Esta función suma un número variable de argumentos, 
    aplica un factor de multiplicación y 
    acepta argumentos de palabras clave adicionales.
    """
    suma = 0
    for num in args:
        suma += num

    suma *= factor  # Aplica el factor de multiplicación

    # Procesa los argumentos de palabras clave
    for clave, valor in kwargs.items():
        print(f"Argumento de palabra clave: {clave} = {valor}")

    return suma