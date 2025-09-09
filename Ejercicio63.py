"""Gestión de tareas:
Crea una clase Tarea con atributos como descripcion y estado (completada o pendiente).
Crea una lista de objetos Tarea.
Implementa funciones para agregar, eliminar y marcar tareas como completadas.
Implementa una función que ordene las tareas por estado."""

class Tarea:
    def __init__(self, descripcion, estado):
        self.descripcion = descripcion
        self.estado = estado
        
    def Programa():
        lista_tareas = []
        elegir_opcion = input("Elegi la opcion: 1-Agregar Tarea, 2-Eliminar Tarea, 3-Cambiar Estado, 4-Salir")
        if elegir_opcion == 4:
            return
        while True:
            if elegir_opcion == 1:
                tarea_agregar = input("Que tarea queres agregar?")
                lista_tareas.append(tarea_agregar)
                
Tarea.Programa()
                
        
