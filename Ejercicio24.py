"""Escribí un programa que, dado un número entero, muestre su valor absoluto. 
Recordá que, para los números positivos su valor absoluto es igual al número 
(el valor absoluto de 52 es 52), mientras que, para los negativos, su valor absoluto es el número multiplicado 
por -1 (el valor absoluto de -52 es 52)."""

def ciclo():
    lista = []
    for i in range(10):
        numero = int(input("ingrese numero: "))
        valor_absoluto = abs(numero)
        lista.append(valor_absoluto)
        print("numero {} = {}".format(i + 1, numero))  # Usando .format()

ciclo()


