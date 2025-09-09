"""Escribí un programa que solicite al usuario el ingreso de un texto y almacene ese texto en una variable. A continuación, mostrar en pantalla la primera letra del texto ingresado. Luego, solicitar al usuario que ingrese un número positivo menor a la cantidad de caracteres que tiene el texto que ingresó (por ejemplo, si escribió la palabra “HOLA”, tendrá que ser un número entre 0 y 4) y almacenar este número en una variable llamada indice.
Mostrar en pantalla el carácter del texto ubicado en la posición dada por indice."""

# Solicitar el ingreso de un texto
texto = input("Ingrese texto: ")

# Verificar que el texto no esté vacío
if texto:
    primera_letra = texto[0]
    print("La primera letra es: " + primera_letra)

    # Solicitar un número positivo menor que la longitud del texto
    longitud_texto = len(texto)  # Obtener la longitud del texto
    indice = int(input(f"Ingrese un número positivo menor a {longitud_texto}: "))

    # Verificar que el número ingresado sea válido
    if 0 <= indice < longitud_texto:
        # Mostrar el carácter en la posición dada por indice
        caracter = texto[indice]
        print(f"El carácter en la posición {indice} es: {caracter}")
    else:
        print("El número ingresado no es válido. Debe ser positivo y menor que la cantidad de caracteres del texto.")
else:
    print("No se ingresó ningún texto.")