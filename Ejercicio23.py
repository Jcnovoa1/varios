"""Escribí un programa para pedir al usuario su nombre y luego el nombre de otra persona, 
almacenando cada nombre en una variable. Luego mostrar en pantalla un valor de verdad que indique si: 
los nombres de ambas personas comienzan con la misma letra ó si terminan con la misma letra. Por ejemplo, 
si los nombres ingresados son María y Marcos, se mostrará True, ya que ambos comienzan con la misma letra. 
Si los nombres son Ricardo y Gonzalo se mostrará True, ya que ambos terminan con la misma letra. 
Si los nombres son Florencia y Lautaro se mostrará False, ya que no coinciden ni la primera ni la última letra."""


def validaciones():
    tu_nombre = input("Ingresa tu nombre: ").lower()
    nombre_otra_persona = input("Ingresa el nombre de otra persona: ").lower()

    if tu_nombre[0] == nombre_otra_persona[0] or tu_nombre[-1] == nombre_otra_persona[-1]:
        print("True")
    else:
        print("False")

validaciones()