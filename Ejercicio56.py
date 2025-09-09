"""3. Clase Libro

Crea una clase llamada Libro que tenga atributos titulo, autor y paginas.
Añade un método llamado mostrar_informacion() que muestre la información del libro en un formato legible.
Crea instancias de la clase Libro con diferentes títulos, autores y números de páginas, y muestra su información."""

class Libro:
     def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    
     def mostrar_informacion(self):
        print(f"El titulo del libro es: {self.titulo}, el autor es: {self.autor} y tiene {self.paginas} paginas")
        
libros  = [Libro("Pedos con olor a jamon", "Carlos el remisero", 1900 ),
           Libro("Matambres caseros", "Humberto el fiambrero", 1900 ),
           Libro("Siendo chimon por 10 dias", "Chimon el gato del 16i", 1900 )]

for Libro in libros:
    info_libros = Libro.mostrar_informacion()
    print(info_libros)