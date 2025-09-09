"""Escribí un programa que solicite ingresar un nombre de usuario y una contraseña. 
Si el nombre es “Gwenevere” y la contraseña es “excalibur”, 
mostrar en pantalla “Usuario y contraseña correctos. Puede ingresar a Camelot”. 
Si el nombre o la contraseña no coinciden, mostrar “Acceso denegado”."""

def programa () :

    nombre_de_usuario = input("ingresar el nombre de usuario")
    contraseña = input ("ingresar contraseña")
    if nombre_de_usuario == "Gwenevere" and contraseña == "excalibur":
        print("Usuario y contraseña correctos. Puede ingresar a Camelot")
    else:
        print("Acceso denegado")
    
programa ()
    