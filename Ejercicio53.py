""""5. Agenda de contactos:

Crea un programa que permita al usuario almacenar y gestionar una lista de contactos.
Utiliza un diccionario para almacenar la información de cada contacto (nombre, teléfono, correo electrónico, etc.).
Permite al usuario agregar, eliminar, buscar y mostrar contactos.
Este proyecto te ayudará a practicar el uso de diccionarios y a crear un programa interactivo."""

def lista_de_contactos():
    contactos = {}
    contador_id = 1
    print("Creando lista de contactos...")
    while True:
        ingresar_opcion = int(input(
            "Ingresar opción:\n"
            "1-Crear Contacto \n"
            "2-Eliminar Contacto \n"
            "3-Buscar Contactos \n"
            "4-Mostrar Contactos \n"
            "5-Salir: "
        ))

        if ingresar_opcion == 5:
            print("Saliendo...")
            break
        elif ingresar_opcion == 1:
            nombre = input("Ingrese nombre: ")
            telefono = input("Ingrese teléfono: ")
            correo = input("Ingrese correo electrónico: ")

            contactos[contador_id] = {
                "nombre": nombre,
                "telefono": telefono,
                "correo": correo,
            }
            contador_id += 1
        elif ingresar_opcion == 2:
            id_eliminar = int(input("Ingrese el ID del contacto a eliminar: "))
            if id_eliminar in contactos:
                del contactos[id_eliminar]
                print(f"Contacto con ID {id_eliminar} eliminado.")
            else:
                print("Contacto no encontrado.")
        elif ingresar_opcion == 3:
            id_buscar = int(input("Ingrese el ID del contacto a buscar: "))
            if id_buscar in contactos:
                contacto = contactos[id_buscar]
                print(f"Contacto ID {id_buscar}: Nombre: {contacto['nombre']}, Teléfono: {contacto['telefono']}, Correo: {contacto['correo']}")
            else:
                print("Contacto no encontrado.")
        elif ingresar_opcion == 4:
            print("Lista de contactos:")
            for id_contacto, contacto in contactos.items():
                print(f"ID: {id_contacto} - Nombre: {contacto['nombre']} - Teléfono: {contacto['telefono']} - Correo: {contacto['correo']}")
        else:
            print("Opción inválida.")


lista_de_contactos()
