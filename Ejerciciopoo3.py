
"""Ejercicio nro 11 – uso del ORM peewee
Desarrollar una aplicación Python que modele las clases “Area” y “Empleado” y que mediante el
ORM peewee se mapeen a las tablas “Areas” y “Empleados” respectivamente de una base de
datos SQLite, también llamada empleados.
La clase Area debe contener los siguientes atributos:
• nombre_area
La clase Empleado debe contener los siguientes atributos:
• nro_legajo
• dni
• nombre
• apellido
• area (Foreign Key)
La estructura de la tabla Areas deberá ser la siguiente:
• id int PRIMARY KEY AUTOINCREMENTAL NOT NULL
• nombre_area text NOT NULL UNIQUE MAX_LENGTH=80
La estructura de la tabla Empleados deberá ser la siguiente:
• id int PRIMARY KEY AUTOINCREMENTAL NOT NULL
• nro_legajo int NOT NULL UNIQUE,
• dni int NOT NULL UNIQUE,
• nombre text NOT NULL,
• apellido text NOT NULL,
• id_area int NOT NULL
La aplicación debe permitir crear las tablas utilizando el método create_tables() del módulo
peewee.
El programa debe solicitar al usuario que ingrese por consola una de las siguientes opciones:
• Opcion 1 Insertar un registro de empleado.
• Opcion 2 Seleccionar un registro de empleado a partir de su número DNI.
• Opcion 3 Seleccionar todos los empleados o los registros de la tabla.
• Opcion 4 Modificar el area de un empleado en función de su número de legajo.
• Opcion 5 Eliminar un empleado a partir del número de legajo.
• Opcion 6 Finalizar.
Cada opción se tiene que ingresar por teclado. Cada una de las sentencias que van a permitir
ejecutar cada opción debe estar en una función por separado (salvo la opción nro 6). Es decir, la
opción 1 “insertar un registro de empleado” tiene su propia función.
Para las operaciones de selección, inserción y modificación de datos se deben utilizar los métodos
provistos por el ORM peewee."""



from peewee import *

db = SqliteDatabase('empleados.db')

class BaseModel(Model):
    class Meta:
        database = db

class Area(BaseModel):
    id = AutoField(column_name='id')
    nombre_area = CharField(unique=True, max_length=80, null=False)

    class Meta:
        table_name = 'Areas'

class Empleado(BaseModel):
    id = AutoField(column_name='id')
    nro_legajo = IntegerField(unique=True, null=False)
    dni = IntegerField(unique=True, null=False)
    nombre = CharField(null=False)
    apellido = CharField(null=False)
    area = ForeignKeyField(Area, backref='empleados', column_name='id_area')

    class Meta:
        table_name = 'Empleados'

def crear_tablas():
    db.connect()
    db.create_tables([Area, Empleado])
    print("Tablas 'Areas' y 'Empleados' creadas exitosamente.")
    db.close()

def insertar_empleado():
    print("\n--- Insertar Nuevo Empleado ---")
    try:
        nro_legajo = int(input("Ingrese el número de legajo: "))
        dni = int(input("Ingrese el DNI: "))
        nombre = input("Ingrese el nombre: ")
        apellido = input("Ingrese el apellido: ")
        nombre_area = input("Ingrese el nombre del área a la que pertenece el empleado: ")

        area, created = Area.get_or_create(nombre_area=nombre_area)

        Empleado.create(
            nro_legajo=nro_legajo,
            dni=dni,
            nombre=nombre,
            apellido=apellido,
            area=area
        )
        print("Empleado insertado correctamente.")
    except ValueError:
        print("Error: Ingrese un número válido para legajo o DNI.")
    except IntegrityError as e:
        print(f"Error al insertar el empleado: {e}. Asegúrese de que el legajo, DNI y nombre de área no estén duplicados.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def seleccionar_empleado_por_dni():
    print("\n--- Seleccionar Empleado por DNI ---")
    try:
        dni_buscar = int(input("Ingrese el DNI del empleado a buscar: "))
        empleado = Empleado.get(Empleado.dni == dni_buscar)
        print("\n--- Detalles del Empleado ---")
        print(f"Legajo: {empleado.nro_legajo}")
        print(f"DNI: {empleado.dni}")
        print(f"Nombre: {empleado.nombre}")
        print(f"Apellido: {empleado.apellido}")
        print(f"Área: {empleado.area.nombre_area}")
    except DoesNotExist:
        print(f"No se encontró ningún empleado con DNI {dni_buscar}.")
    except ValueError:
        print("Error: Ingrese un número válido para el DNI.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def seleccionar_todos_los_empleados():
    print("\n--- Todos los Empleados ---")
    empleados = Empleado.select().order_by(Empleado.apellido)
    if empleados:
        for emp in empleados:
            print(f"Legajo: {emp.nro_legajo}, DNI: {emp.dni}, Nombre: {emp.nombre} {emp.apellido}, Área: {emp.area.nombre_area}")
    else:
        print("No hay empleados registrados en la base de datos.")

def modificar_area_empleado():
    print("\n--- Modificar Área de Empleado ---")
    try:
        legajo_modificar = int(input("Ingrese el número de legajo del empleado a modificar: "))
        empleado = Empleado.get(Empleado.nro_legajo == legajo_modificar)

        nuevo_nombre_area = input("Ingrese el nuevo nombre del área para este empleado: ")
        
        nueva_area, created = Area.get_or_create(nombre_area=nuevo_nombre_area)

        empleado.area = nueva_area
        empleado.save()
        print(f"Área del empleado con legajo {legajo_modificar} modificada correctamente a '{nueva_area.nombre_area}'.")
    except DoesNotExist:
        print(f"No se encontró ningún empleado con legajo {legajo_modificar}.")
    except ValueError:
        print("Error: Ingrese un número válido para el legajo.")
    except IntegrityError as e:
        print(f"Error al modificar el área: {e}. Asegúrese de que el nombre de área sea válido.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def eliminar_empleado():
    print("\n--- Eliminar Empleado ---")
    try:
        legajo_eliminar = int(input("Ingrese el número de legajo del empleado a eliminar: "))
        empleado = Empleado.get(Empleado.nro_legajo == legajo_eliminar)
        empleado.delete_instance()
        print(f"Empleado con legajo {legajo_eliminar} eliminado correctamente.")
    except DoesNotExist:
        print(f"No se encontró ningún empleado con legajo {legajo_eliminar}.")
    except ValueError:
        print("Error: Ingrese un número válido para el legajo.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def main():
    crear_tablas()

    while True:
        print("\n--- Menú Principal ---")
        print("1. Insertar un registro de empleado")
        print("2. Seleccionar un registro de empleado a partir de su número DNI")
        print("3. Seleccionar todos los empleados")
        print("4. Modificar el área de un empleado en función de su número de legajo")
        print("5. Eliminar un empleado a partir del número de legajo")
        print("6. Finalizar")

        opcion = input("Ingrese su opción: ")

        db.connect()
        try:
            if opcion == '1':
                insertar_empleado()
            elif opcion == '2':
                seleccionar_empleado_por_dni()
            elif opcion == '3':
                seleccionar_todos_los_empleados()
            elif opcion == '4':
                modificar_area_empleado()
            elif opcion == '5':
                eliminar_empleado()
            elif opcion == '6':
                print("Programa finalizado.")
                break
            else:
                print("Opción no válida. Por favor, ingrese un número del 1 al 6.")
        finally:
            db.close()

if __name__ == "__main__":
    main()