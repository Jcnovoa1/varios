"""Escribir una función que permita calcular la duración en segundos de un intervalo dado en horas, minutos y segundos.
"""

horas = int(input("ingresar horas: "))
minutos = int(input("ingresar minutos: "))
segundos = int(input("ingresar segundos: "))

horas_a_segundos = horas*3600
minutos_a_segundos = minutos*60
    
segundos_totales = horas_a_segundos + minutos_a_segundos + segundos


print ("los segundos totales son: " + str(segundos_totales))