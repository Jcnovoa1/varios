# Crear una lista de números del 1 al 10 y calcular la suma

def Bucle (): 
        lista = []
        for i in range(10):
            recorrido = int(input(f"Introduce número {i+1}: "))
            lista.append(recorrido)
        return lista    
            
            
# Llama a la función y almacena la lista resultante
mi_lista = Bucle()

# Imprime la lista completa
print(mi_lista)

# Calcular Suma

suma = sum(mi_lista)
print (suma)

