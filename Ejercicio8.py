"""Usando la función del ejercicio anterior, escribir un programa que pida al usuario dos intervalos expresados en horas, minutos y segundos, sume sus duraciones, y muestre por pantalla la duración total en horas, minutos y segundos.
"""
horas = int(input("ingresar horas: "))
minutos = int(input("ingresar minutos: "))
segundos = int(input("ingresar segundos: "))

horas_a_segundos = horas*3600
minutos_a_segundos = minutos*60
    
segundos_totales = horas_a_segundos + minutos_a_segundos + segundos

horas2 = int(input("ingresar horas2 : "))
minutos2 = int(input("ingresar minutos2 : "))
segundos2 = int(input("ingresar segundos2 : "))

horas_a_segundos2 = horas2*3600
minutos_a_segundos2 = minutos2*60
    
segundos_totales2 = horas_a_segundos2 + minutos_a_segundos2 + segundos2

segundos_sumados = segundos_totales + segundos_totales2

# Convertir los segundos totales de nuevo a horas, minutos y segundos
horas_resultado = segundos_sumados // 3600
minutos_resultado = (segundos_sumados % 3600) // 60
segundos_resultado = segundos_sumados % 60

# Mostrar el resultado
print(f"La duración total es: {horas_resultado} horas, {minutos_resultado} minutos y {segundos_resultado} segundos.")


