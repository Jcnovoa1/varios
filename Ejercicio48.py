"""Gestor de tareas:

Crea un programa que permita al usuario agregar, eliminar y listar tareas pendientes.
Utiliza listas para almacenar las tareas y funciones para realizar diferentes acciones.
Este proyecto te introducirá al concepto de estructuras de datos y cómo utilizarlas para organizar información en Python.
Recursos adicionales"""

lista = []

def programa_listas():
    crear_lista = print("creando lista...")
    
    while True:
        ingresar_opcion = int(input("Ingresar opción: 1-Agregar Tarea, 2-Eliminar Tarea, 3-Mostrar Lista, 4-Salir: "))
        
        if ingresar_opcion == 4:
            print("Saliendo...")
            break
        elif ingresar_opcion == 1:
            nueva_tarea = input("Que tarea deseas agregar?")
            lista.append(nueva_tarea)
        elif ingresar_opcion == 2:
            tarea_a_eliminar = input("Que tarea quieres eliminar?")
            lista.remove(tarea_a_eliminar)
        else:
            ingresar_opcion == 3
            print(lista)

programa_listas()