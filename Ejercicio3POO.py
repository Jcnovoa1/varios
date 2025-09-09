numero1 = int(input("ingresa primer numero "))
numero2 = int(input("ingresa segundo numero "))
numero3 = int(input("ingresa tercer numero "))
numero4 = int(input("ingresa cuarto numero "))
numero5 = int(input("ingresa quinto numero "))

lista=[]

lista.append(numero1)
lista.append(numero2)
lista.append(numero3)
lista.append(numero4)
lista.append(numero5)

if len(lista) != len(set(lista)):
    print("hay duplicados")
else:
    print("no hay duplicados")




