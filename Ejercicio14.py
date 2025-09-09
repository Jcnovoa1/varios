"""Escribí un programa que solicite al usuario ingresar la cantidad de kilómetros recorridos por una motocicleta y la cantidad de litros de combustible que consumió durante ese recorrido. Mostrar el consumo de combustible por kilómetro."""

Kilometros_recorridos = int(input("ingresar cantidad de kilometros recorridos "))
Litros_Combustible_Consumidos = int(input("Ingresas cantidad de litros de combustible consumidos "))

Consumo_Combustible = Litros_Combustible_Consumidos/Kilometros_recorridos

print("Los litros por kilometros son " + str(Consumo_Combustible) )