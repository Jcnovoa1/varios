"""Escribir una función que permita calcular la duración en segundos de un intervalo dado en horas, minutos y segundos."""

def Calcular_segundos ():
    ingresar_horas = int(input("ingrese cantidad de horas"))
    ingresar_minutos = int(input("ingrese cantidad de minutos"))
    ingresar_segundos = int(input("ingrese cantidad de segundos"))
    segundos_totales = ingresar_horas * 3600 + ingresar_minutos * 60 + ingresar_segundos
    print(segundos_totales)
    
Calcular_segundos()