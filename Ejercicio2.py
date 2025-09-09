class ListaDeTareas:
    def __init__(self):
        # Inicializa el atributo privado lista_tareas como una lista vacía
        self.__lista_tareas = []

    def agregarTarea(self, tarea):
        # Verifica si la tarea ya está en la lista
        if tarea not in self.__lista_tareas:
            self.__lista_tareas.append(tarea)
            return "Tarea agregada correctamente a la lista"
        else:
            return "La tarea ya está en la lista"

    def quitarTarea(self, tarea):
        # Verifica si la tarea está en la lista antes de intentar eliminarla
        if tarea in self.__lista_tareas:
            self.__lista_tareas.remove(tarea)
            return "Tarea eliminada correctamente de la lista"
        else:
            return "La tarea no fue eliminada de la lista (no existe en la lista)"

    def mostrarTareas(self):
        # Retorna la lista de tareas
        return self.__lista_tareas.copy()

# Ejemplo de uso
if __name__ == "__main__":
    lista = ListaDeTareas()
    
    # Agregar tareas
    print(lista.agregarTarea("Comprar leche"))  # Tarea agregada correctamente a la lista
    print(lista.agregarTarea("Estudiar Python"))  # Tarea agregada correctamente a la lista
    print(lista.agregarTarea("Comprar leche"))  # La tarea ya está en la lista

    # Mostrar tareas
    print("Lista de tareas:", lista.mostrarTareas())  # Lista de tareas: ['Comprar leche', 'Estudiar Python']

    # Quitar tareas
    print(lista.quitarTarea("Estudiar Python"))  # Tarea eliminada correctamente de la lista
    print(lista.quitarTarea("Estudiar Python"))  # La tarea no fue eliminada de la lista (no existe en la lista)

    # Mostrar tareas
    print("Lista de tareas después de eliminar:", lista.mostrarTareas())  # Lista de tareas después de eliminar: ['Comprar leche']
