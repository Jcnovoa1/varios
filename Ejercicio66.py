"""Usando la función del ejercicio anterior, escribir un programa que pida al usuario dos intervalos expresados en horas, minutos y segundos, sume sus duraciones, y muestre por pantalla la duración total en horas, minutos y segundos."""

def Calcular_segundos ():
    ingresar_horas1 = int(input("ingrese cantidad de horas "))
    ingresar_minutos1 = int(input("ingrese cantidad de minutos "))
    ingresar_segundos1 = int(input("ingrese cantidad de segundos "))
    ingresar_horas2 = int(input("ingrese cantidad de horas "))
    ingresar_minutos2 = int(input("ingrese cantidad de minutos "))
    ingresar_segundos2 = int(input("ingrese cantidad de segundos "))
    
    segundos_totales = ingresar_horas1 * 3600 + ingresar_minutos1 * 60 + ingresar_segundos1 + ingresar_horas2 * 3600 + ingresar_minutos2 * 60 + ingresar_segundos2
    print(segundos_totales)
    
Calcular_segundos()