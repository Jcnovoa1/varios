"""1. Generador de contraseñas:

Crea un programa que genere contraseñas seguras y aleatorias.
Permite al usuario especificar la longitud de la contraseña y los tipos de caracteres que desea incluir
(letras mayúsculas, minúsculas, números, símbolos).
Este proyecto te ayudará a practicar el uso de módulos como random y a trabajar con cadenas de texto."""

import random
import string

def Creador_contraseñas ():
    lista= []
    caracteres = string.ascii_letters + string.digits + string.punctuation
    
    while True:
        ingresar_opcion = int(input("Ingresar opción:\n" 
                                    "1-Crear Contraseña \n" 
                                    "2-Eliminar Contraseña \n" 
                                    "3-Mostrar Lista de contraseñas \n" 
                                    "4-Salir: "))
        
        if ingresar_opcion == 4:
            print("Saliendo...")
            break
        elif ingresar_opcion == 1:
            longitud = int(input("ingrese la cantidad de digitos"))  # Longitud de la contraseña
            nueva_contraseña = ''.join(random.choice(caracteres) for i in range(longitud))
            lista.append(nueva_contraseña)
        elif ingresar_opcion == 2:
            contraseña_a_eliminar = input("Que contraseña quieres eliminar?")
            lista.remove(contraseña_a_eliminar)
        else:
            ingresar_opcion == 3
            print(lista)



Creador_contraseñas()