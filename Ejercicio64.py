"""Biblioteca de libros:
Crea una clase Libro con atributos como titulo, autor y disponible.
Crea una clase Biblioteca que contenga una lista de objetos Libro.
Implementa métodos para prestar y devolver libros.
Implementa una función para buscar libros por autor."""

class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True  # Inicialización correcta

    def mostrar_libro(self):  # self agregado
        return f'"{self.titulo}" de {self.autor} (Disponible: {self.disponible})'

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):  # self agregado
        self.libros.append(libro)

    def prestar_libro(self, titulo):  # self agregado
        for libro in self.libros:
            if libro.titulo == titulo and libro.disponible:
                libro.disponible = False
                return f'Libro "{titulo}" prestado.'
        return f'Libro "{titulo}" no disponible o no encontrado.'

    def devolver_libro(self, titulo):  # self agregado
        for libro in self.libros:
            if libro.titulo == titulo and not libro.disponible:
                libro.disponible = True
                return f'Libro "{titulo}" devuelto.'
        return f'Libro "{titulo}" no encontrado o no estaba prestado.'

    def buscar_por_autor(self, autor):  # self agregado
        resultados = [libro for libro in self.libros if libro.autor == autor]
        if resultados:
            return '\n'.join(str(libro.mostrar_libro()) for libro in resultados) #llamo a mostrar libro desde la instancia libro.
        return f'No se encontraron libros de {autor}.'

# Ejemplo de uso corregido
biblioteca = Biblioteca()
biblioteca.agregar_libro(Libro("Cien años de soledad", "Gabriel García Márquez"))
biblioteca.agregar_libro(Libro("1984", "George Orwell"))
biblioteca.agregar_libro(Libro("El Señor de los Anillos", "J.R.R. Tolkien"))

print(biblioteca.prestar_libro("1984"))
print(biblioteca.buscar_por_autor("Gabriel García Márquez"))
print(biblioteca.devolver_libro("1984"))
print(biblioteca.buscar_por_autor("George Orwell"))