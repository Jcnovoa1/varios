"""Uso de Clases y Objetos – Ejercicio 2

Crear una clase llamada ListaDeTareas con los siguientes atributos y métodos:
 Atributo de instancia privado “lista_tareas” de tipo list.
 Método de instancia público “agregarTarea(tarea)”, que recibe como argumento
una tarea que debe ser agregada a la lista de tareas (atributo “lista_tareas”) y
retorna el string “Tarea agregada correctamente a la lista” ó “La tarea no fue
agregada a la lista” en caso que la tarea se haya agregado o no a la lista
respectivamente.
 Método de instancia público “quitarTarea(tarea)”, que recibe como argumento una
tarea que debe ser eliminada de la lista de tareas (atributo “lista_tareas”) y retorna
el string “Tarea eliminada correctamente de la lista” ó “La tarea no fue eliminada de
la lista” en caso que la tarea se haya eliminado o no de la lista respectivamente.
 Método de instancia público “mostrarTareas()”, que no recibe ningún argumento y
retorna la lista de tareas (atributo “lista_tareas”) .
Luego, se debe crear una instancia de ListaDeTareas, agregar tareas a la lista, eliminar
tareas de la lista y finalmente imprimir la lista completa de tareas.
Nota: el método “quitarTarea(tarea)” debe validar si la tarea a eliminar existe en la lista
antes de ser eliminada."""

class ListaDeTareas :
    def __init__(self,lista_tareas):
       self.__lista_tareas = lista_tareas
       
lista_tareas = []

def agregarTarea(tarea):
    if tarea not in lista_tareas:
        lista_tareas.append(tarea)
        print(f"Tarea '{tarea}' agregada correctamente a la lista")
    else:
        print(f"La tarea '{tarea}' no fue agregada a la lista")
        
def quitarTarea (tarea):
    if tarea in lista_tareas:
        lista_tareas.remove(tarea)
        print(f"Tarea '{tarea}' eliminada correctamente de la lista")
    else:
        print(f"La tarea '{tarea}' no fue eliminada a la lista")
        
def mostrarTareas ():
    print(lista_tareas)
    
agregarTarea("Comer")
agregarTarea("Dormir")
agregarTarea("Jugar")
quitarTarea("Ver TV")
quitarTarea("Dormir")
agregarTarea("Comer")
mostrarTareas()