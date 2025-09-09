"""Inventario de productos:
Crea una clase Producto con atributos como nombre, precio y cantidad.
Crea una lista de objetos Producto.
Calcula el valor total del inventario.
Crea una función que busque un producto por nombre."""

class Producto:
    def __init__(self, nombre, precio, cantidad, id):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.id = id
    def Calcular_valor_inventario ():
        valor_inventario = 0
        for producto in Lista_producto:
            valor_inventario += producto.precio*producto.cantidad
        return valor_inventario
    def Buscar_producto ():
        Producto_a_buscar = input("¿ingrese ID del producto que quiere buscar?")
        for producto in Lista_producto:
            if producto.id == int(Producto_a_buscar):
                return producto
            else:
                print("no existe")
            
        
        
Lista_producto = [Producto("Pelota", 10, 50,1),
                  Producto("Payana", 50, 23,2),
                  Producto("Palo", 20, 60,3)]

Valor_inventario = Producto.Calcular_valor_inventario()
print(f"el valor del inventario es {Valor_inventario}") 
Producto_buscado = Producto.Buscar_producto()
print(f"el producto buscado es {Producto_buscado.nombre}")    
    