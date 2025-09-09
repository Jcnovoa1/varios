"""4. Clase CuentaBancaria

Crea una clase llamada CuentaBancaria que tenga atributos titular y saldo.
Añade un método llamado depositar() que permita depositar una cantidad en la cuenta.
Añade un método llamado retirar() que permita retirar una cantidad de la cuenta (verifica que haya suficiente saldo).
Crea una instancia de la clase CuentaBancaria, realiza algunas operaciones de depósito y retiro, y muestra el saldo final."""

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
       
    def depositar (self, cantidad):
        self.saldo += cantidad
        print(f"Se depositaron {cantidad} en la cuenta. Nuevo saldo: {self.saldo}")

    def retirar (self, cantidad):
        if self.saldo >= cantidad:
            self.saldo -= cantidad
            print(f"Se retiraron {cantidad} de la cuenta. Nuevo saldo: {self.saldo}")
        else:
            print("Saldo insuficiente.")
    
Mi_cuentabancaria = CuentaBancaria("Carlos", 4000)


def programa ():
    while True:  # Bucle infinito hasta que el usuario diga "salir"
        operacion = input("¿Qué operación desea realizar? (depositar/retirar/salir): ").lower()

        if operacion == "depositar":
            cantidad = int(input("¿Qué importe desea depositar? "))
            Mi_cuentabancaria.depositar(cantidad)
        elif operacion == "retirar":
            cantidad = int(input("¿Qué importe desea retirar? "))
            Mi_cuentabancaria.retirar(cantidad)
        elif operacion == "salir":
            print("Saliendo del programa...")
            break  # Sale del bucle
        else:
            print("Operación inválida. Intente de nuevo.")
            
programa()

