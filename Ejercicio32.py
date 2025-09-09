"""Escribí un programa que, 
dada una frase por el usuario, 
muestre la cantidad total de vocales (tanto mayúsculas como minúsculas) que contiene."""

def contar_vocales(frase):
    """Cuenta la cantidad de vocales (mayúsculas y minúsculas) en una frase (usando casefold())."""
    vocales = "aeiou"
    cantidad_vocales = 0
    for letra in frase.casefold():
        if letra in vocales:
            cantidad_vocales += 1
    return cantidad_vocales

frase = input("Ingresa una frase: ")
cantidad = contar_vocales(frase)
print(f"La frase contiene {cantidad} vocales.")
    
    
    
