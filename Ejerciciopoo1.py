"""Ejercicio cuentas bancarias – clases y métodos abstactos
Desarrollar en Python un software que implemente un modelo de gestión bancaria de acuerdo a
los siguientes requerimientos:
Se debe crear una clase abstracta llamada CuentaBancaria, una clase CajaDeAhorro y una clase
CuentaCorriente, ambas que hereden de CuentaBancaria. Una clase Cliente que entre sus
atributos tenga una lista de elementos de tipo CuentaBancaria, y una clase Banco que entre sus
atributos tenga una lista de elementos de tipo Cliente.
La clase CuentaBancaria, debe contener:
• Atributos de instancia:
o nro_cuenta de tipo string.
o cbu de tipo string.
o alias de tipo string.
o saldo de tipo float.
o movimientos de tipo list.
• Método constructor:
o __init__ (self, *args) para inicializar los atributos de instancia nro_cuenta, cbu, alias y saldo
con los valores recibidos como parámetros; y el atributo movimientos como una nueva
lista.
• Métodos de instancia:
o consultar_saldo (), que retorna el saldo de la cuenta.
o depositar (monto_a_depositar de tipo float), que retorna un booleano indicando si la
operación se realizó correctamente o no. En caso que el depósito se haya realizado
correctamente, y luego de haber actualizado el saldo, debe agregar un nuevo elemento a
la lista movimientos, donde elemento será una tupla que tendrá los siguientes elementos:
fecha de tipo date, “depósito”, monto depositado y saldo.
• Métodos abstractos:
o extraer (monto_a_extraer de tipo float), que retorna un valor booleano. En caso que la
extracción se haya realizado correctamente, y luego de haber actualizado el saldo, debe
agregar un nuevo elemento a la lista movimientos, donde elemento será una tupla que
tendrá los siguientes elementos: fecha de tipo date, “extracción”, monto extraído y saldo.
o transferir (monto_a_transferir de tipo float, cuenta_destino de tipo CuentaBancaria), que
retorna un valor booleano. En caso que la transferencia se haya realizado correctamente,
y luego de haber actualizado el saldo, debe agregar un nuevo elemento a la lista
movimientos, donde elemento será una tupla que tendrá los siguientes elementos: fecha
de tipo date, “transferencia”, monto transferido y saldo.
La clase CajaDeAhorro debe contener:
• Atributos de instancia:
o monto_limite_extracciones de tipo float.
o monto_limite_transferencias de tipo float.
o cant_extracciones_disponibles de tipo int.
o cant_transferencias_disponibles de tipo int.

• Método constructor:
o __init__(self, args *) para inicializar los atributos de instancia nro_cuenta, alias, cbu, saldo,
monto_limite_extracciones, monto_limite_transferencias, cant_extracciones_disponibles
y cant_transferencias_disponibles con los valores recibidos como parámetros.
• Métodos de instancia:
o extraer (monto_a_extraer de tipo float), que retorna un booleano indicando si la operación
se realizó correctamente o no. La extracción se considerará como correcta si
monto_a_extraer es mayor a cero, si monto_a_extraer no es superior al saldo, si
monto_a_extraer no es superior al monto_limite_extracciones y si la
cant_extracciones_disponibles es mayor a cero, en cuyo caso se deberá actualizar el saldo
y cant_extracciones_disponibles; e invocar al método heredado para registrar el
movimiento.
o transferir (monto_a_transferir de tipo float, cuenta_destino de tipo CuentaBancaria), que
retorna un booleano indicando si la operación se realizó correctamente o no. La
transferencia se considerará como correcta si monto_a_transferir es mayor a cero, si
monto_a_transferir no es superior al saldo, si monto_a_transferir no es superior al
monto_limite_transferencias y si la cant_transferencias_disponibles es mayor a cero, en
cuyo caso se deberá actualizar el saldo y cant_transferencias_disponibles de la cuenta
origen y el saldo de la cuenta destino; e invocar al método heredado para registrar el
movimiento.
La clase CuentaCorriente debe contener:
• Atributos de instancia:
o monto_maximo_descubierto de tipo float.
• Método constructor:
o __init__(self, *args) para inicializar los atributos de instancia nro_cuenta, alias, cbu, saldo
y monto_maximo_descubierto con los valores recibidos como parámetros.
• Métodos de instancia:
o extraer (monto_a_extraer de tipo float), que retorna un booleano indicando si la operación
se realizó correctamente o no. La extracción se considerará como correcta si
monto_a_extraer es mayor a cero, si monto_a_extraer no es superior al saldo más el
monto_maximo_descubierto, en cuyo caso se deberá actualizar el saldo; e invocar al
método heredado para registrar el movimiento.
o transferir (monto_a_transferir de tipo float, cuenta_destino de tipo CuentaBancaria), que
retorna un booleano indicando si la operación se realizó correctamente o no. La
transferencia se considerará como correcta si monto_a_transferir es mayor a cero, si
monto_a_transferir no es superior al saldo más el monto_maximo_descubierto, en cuyo
caso se deberá actualizar el saldo de la cuenta origen y el saldo de la cuenta destino; e
invocar al método heredado para registrar el movimiento.
La clase Cliente debe contener:
• Atributos de instancia:
o razon_social de tipo string.
o cuit de tipo string.
o tipo_persona de tipo string (física o jurídica).
o domicilio de tipo string.
o cuentas_bancarias de tipo list.

• Método constructor:
o __init__(self, *args) para inicializar los atributos de instancia razon_social, cuit,
tipo_persona y domicilio con los valores recibidos como parámetros, y el atributo
cuentas_bancarias como una nueva lista.
• Métodos de instancia:
o crear_nueva_cuenta_bancaria (), que retorna un booleano indicando si la operación se
realizó correctamente. Para crear una nueva instancia de CuentaBancaria se debe indicar
el tipo de cuenta (CajaDeAhorro o CuentaCorriente) e ingresar nro_cuenta, alias, cbu, saldo
y demás valores necesarios según el tipo de cuenta. El nuevo objeto CuentaBancaria debe
agregarse a la lista cuentas_bancarias.
La clase Banco debe contener:
• Atributos de instancia:
o nombre de tipo string.
o domicilio de tipo string.
o clientes de tipo list.
• Método constructor:
o __init__(self, *args) para inicializar los atributos de instancia nombre y domicilio con los
valores recibidos como parámetros, y el atributo clientes como una nueva lista.
• Métodos de instancia:
o crear_nuevo_cliente (), que retorna un booleano indicando si la operación se realizó
correctamente. Para crear una nueva instancia de Cliente se debe ingresar razon_social,
cuit, tipo_persona y domicilio. El nuevo objeto Cliente debe agregarse a la lista clientes.
Para validar el modelo de gestión bancaria implementado, incluya una función main() con las
instrucciones necesarias para crear un objeto Banco, tres instancias de Clientes (como mínimo)
cada uno de ellos con dos objetos CuentaBancaria (como mínimo), uno de tipo CajaDeAhorro y
otro de tipo CuentaCorriente.
Luego simule varias operaciones de depósito, extracción y transferencias entre las cuentas.
Finalmente, muestre por pantalla los datos de los clientes del banco, con los saldos de sus cuentas
y el registro de los movimientos de las mismas.
Nota:
Todos los atributos de instancia declarados en las clases deberán ser privados y accesibles
mediante propiedades públicas de tipo getters y setters (usando el decorador @property).
Para trabajar con fechas debe importar el módulo datetime."""


from abc import ABC, abstractmethod
from datetime import date

# Primero, la clase abstracta para las cuentas
class CuentaBancaria(ABC):
    def __init__(self, nro_cuenta, cbu, alias, saldo):
        self.__nro_cuenta = nro_cuenta
        self.__cbu = cbu
        self.__alias = alias
        self.__saldo = saldo
        self.__movimientos = []

    # Getters y setters, como me pediste con @property
    @property
    def nro_cuenta(self):
        return self.__nro_cuenta

    @nro_cuenta.setter
    def nro_cuenta(self, nuevo_nro):
        self.__nro_cuenta = nuevo_nro

    @property
    def cbu(self):
        return self.__cbu

    @cbu.setter
    def cbu(self, nuevo_cbu):
        self.__cbu = nuevo_cbu

    @property
    def alias(self):
        return self.__alias

    @alias.setter
    def alias(self, nuevo_alias):
        self.__alias = nuevo_alias

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, nuevo_saldo):
        self.__saldo = nuevo_saldo

    @property
    def movimientos(self):
        return self.__movimientos

    # Métodos que no son abstractos
    def consultar_saldo(self):
        return self.__saldo

    def depositar(self, monto_a_depositar):
        if monto_a_depositar > 0:
            self.__saldo += monto_a_depositar
            self.__movimientos.append((date.today(), "depósito", monto_a_depositar, self.__saldo))
            return True
        return False

    # Métodos abstractos que después van a tener que implementar las clases hijas
    @abstractmethod
    def extraer(self, monto_a_extraer):
        pass

    @abstractmethod
    def transferir(self, monto_a_transferir, cuenta_destino):
        pass

# Ahora la Caja de Ahorro
class CajaDeAhorro(CuentaBancaria):
    def __init__(self, nro_cuenta, cbu, alias, saldo, monto_limite_extracciones, monto_limite_transferencias, cant_extracciones_disponibles, cant_transferencias_disponibles):
        super().__init__(nro_cuenta, cbu, alias, saldo)
        self.__monto_limite_extracciones = monto_limite_extracciones
        self.__monto_limite_transferencias = monto_limite_transferencias
        self.__cant_extracciones_disponibles = cant_extracciones_disponibles
        self.__cant_transferencias_disponibles = cant_transferencias_disponibles

    # Getters y setters para lo nuevo de CajaDeAhorro
    @property
    def monto_limite_extracciones(self):
        return self.__monto_limite_extracciones

    @monto_limite_extracciones.setter
    def monto_limite_extracciones(self, nuevo_limite):
        self.__monto_limite_extracciones = nuevo_limite

    @property
    def monto_limite_transferencias(self):
        return self.__monto_limite_transferencias

    @monto_limite_transferencias.setter
    def monto_limite_transferencias(self, nuevo_limite):
        self.__monto_limite_transferencias = nuevo_limite

    @property
    def cant_extracciones_disponibles(self):
        return self.__cant_extracciones_disponibles

    @cant_extracciones_disponibles.setter
    def cant_extracciones_disponibles(self, nueva_cant):
        self.__cant_extracciones_disponibles = nueva_cant

    @property
    def cant_transferencias_disponibles(self):
        return self.__cant_transferencias_disponibles

    @cant_transferencias_disponibles.setter
    def cant_transferencias_disponibles(self, nueva_cant):
        self.__cant_transferencias_disponibles = nueva_cant

    def extraer(self, monto_a_extraer):
        if (monto_a_extraer > 0 and
            monto_a_extraer <= self.saldo and
            monto_a_extraer <= self.__monto_limite_extracciones and
            self.__cant_extracciones_disponibles > 0):
            self.saldo -= monto_a_extraer
            self.__cant_extracciones_disponibles -= 1
            self.movimientos.append((date.today(), "extracción", monto_a_extraer, self.saldo))
            return True
        return False

    def transferir(self, monto_a_transferir, cuenta_destino):
        if (monto_a_transferir > 0 and
            monto_a_transferir <= self.saldo and
            monto_a_transferir <= self.__monto_limite_transferencias and
            self.__cant_transferencias_disponibles > 0):
            self.saldo -= monto_a_transferir
            cuenta_destino.saldo += monto_a_transferir # Acá actualizo el saldo de la otra cuenta
            self.__cant_transferencias_disponibles -= 1
            self.movimientos.append((date.today(), "transferencia", monto_a_transferir, self.saldo))
            cuenta_destino.movimientos.append((date.today(), "transferencia", monto_a_transferir, cuenta_destino.saldo)) # También registro en la otra cuenta
            return True
        return False

# Y ahora la Cuenta Corriente
class CuentaCorriente(CuentaBancaria):
    def __init__(self, nro_cuenta, cbu, alias, saldo, monto_maximo_descubierto):
        super().__init__(nro_cuenta, cbu, alias, saldo)
        self.__monto_maximo_descubierto = monto_maximo_descubierto

    # Getter y setter para el descubierto
    @property
    def monto_maximo_descubierto(self):
        return self.__monto_maximo_descubierto

    @monto_maximo_descubierto.setter
    def monto_maximo_descubierto(self, nuevo_monto):
        self.__monto_maximo_descubierto = nuevo_monto

    def extraer(self, monto_a_extraer):
        if (monto_a_extraer > 0 and
            monto_a_extraer <= (self.saldo + self.__monto_maximo_descubierto)):
            self.saldo -= monto_a_extraer
            self.movimientos.append((date.today(), "extracción", monto_a_extraer, self.saldo))
            return True
        return False

    def transferir(self, monto_a_transferir, cuenta_destino):
        if (monto_a_transferir > 0 and
            monto_a_transferir <= (self.saldo + self.__monto_maximo_descubierto)):
            self.saldo -= monto_a_transferir
            cuenta_destino.saldo += monto_a_transferir # Actualizo el saldo de la otra cuenta
            self.movimientos.append((date.today(), "transferencia", monto_a_transferir, self.saldo))
            cuenta_destino.movimientos.append((date.today(), "transferencia", monto_a_transferir, cuenta_destino.saldo)) # Y también en la otra cuenta
            return True
        return False

# La clase Cliente
class Cliente:
    def __init__(self, razon_social, cuit, tipo_persona, domicilio):
        self.__razon_social = razon_social
        self.__cuit = cuit
        self.__tipo_persona = tipo_persona
        self.__domicilio = domicilio
        self.__cuentas_bancarias = []

    # Getters y setters para el cliente
    @property
    def razon_social(self):
        return self.__razon_social

    @razon_social.setter
    def razon_social(self, nueva_razon):
        self.__razon_social = nueva_razon

    @property
    def cuit(self):
        return self.__cuit

    @cuit.setter
    def cuit(self, nuevo_cuit):
        self.__cuit = nuevo_cuit

    @property
    def tipo_persona(self):
        return self.__tipo_persona

    @tipo_persona.setter
    def tipo_persona(self, nuevo_tipo):
        self.__tipo_persona = nuevo_tipo

    @property
    def domicilio(self):
        return self.__domicilio

    @domicilio.setter
    def domicilio(self, nuevo_domicilio):
        self.__domicilio = nuevo_domicilio

    @property
    def cuentas_bancarias(self):
        return self.__cuentas_bancarias

    def crear_nueva_cuenta_bancaria(self, tipo_cuenta, **kwargs):
        nueva_cuenta = None
        if tipo_cuenta == "CajaDeAhorro":
            nueva_cuenta = CajaDeAhorro(
                kwargs.get("nro_cuenta"),
                kwargs.get("cbu"),
                kwargs.get("alias"),
                kwargs.get("saldo"),
                kwargs.get("monto_limite_extracciones"),
                kwargs.get("monto_limite_transferencias"),
                kwargs.get("cant_extracciones_disponibles"),
                kwargs.get("cant_transferencias_disponibles")
            )
        elif tipo_cuenta == "CuentaCorriente":
            nueva_cuenta = CuentaCorriente(
                kwargs.get("nro_cuenta"),
                kwargs.get("cbu"),
                kwargs.get("alias"),
                kwargs.get("saldo"),
                kwargs.get("monto_maximo_descubierto")
            )

        if nueva_cuenta:
            self.__cuentas_bancarias.append(nueva_cuenta)
            return True
        return False

# La clase Banco, que es la que va a tener todo
class Banco:
    def __init__(self, nombre, domicilio):
        self.__nombre = nombre
        self.__domicilio = domicilio
        self.__clientes = []

    # Getters y setters del banco
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @property
    def domicilio(self):
        return self.__domicilio

    @domicilio.setter
    def domicilio(self, nuevo_domicilio):
        self.__domicilio = nuevo_domicilio

    @property
    def clientes(self):
        return self.__clientes

    def crear_nuevo_cliente(self, razon_social, cuit, tipo_persona, domicilio):
        nuevo_cliente = Cliente(razon_social, cuit, tipo_persona, domicilio)
        self.__clientes.append(nuevo_cliente)
        return True

# Función principal para probar todo
def main():
    # Creamos un banco, piola
    banco = Banco("Banco Pirulo", "Calle Falsa 123")

    # Creamos clientes, como mínimo 3
    banco.crear_nuevo_cliente("Juan Pérez", "20-12345678-9", "física", "Av. Siempre Viva 742")
    banco.crear_nuevo_cliente("Maria García", "27-98765432-1", "física", "Rivadavia 500")
    banco.crear_nuevo_cliente("Empresa XYZ S.A.", "30-11223344-5", "jurídica", "Corrientes 980")

    # A cada cliente le agregamos cuentas, una Caja de Ahorro y una Cuenta Corriente
    # Cliente 1: Juan
    banco.clientes[0].crear_nueva_cuenta_bancaria(
        "CajaDeAhorro",
        nro_cuenta="CA001",
        cbu="0001",
        alias="juan.ahorro",
        saldo=1000.0,
        monto_limite_extracciones=500.0,
        monto_limite_transferencias=1000.0,
        cant_extracciones_disponibles=5,
        cant_transferencias_disponibles=3
    )
    banco.clientes[0].crear_nueva_cuenta_bancaria(
        "CuentaCorriente",
        nro_cuenta="CC001",
        cbu="0002",
        alias="juan.cc",
        saldo=500.0,
        monto_maximo_descubierto=200.0
    )

    # Cliente 2: Maria
    banco.clientes[1].crear_nueva_cuenta_bancaria(
        "CajaDeAhorro",
        nro_cuenta="CA002",
        cbu="0003",
        alias="maria.ahorro",
        saldo=2000.0,
        monto_limite_extracciones=700.0,
        monto_limite_transferencias=1500.0,
        cant_extracciones_disponibles=3,
        cant_transferencias_disponibles=2
    )
    banco.clientes[1].crear_nueva_cuenta_bancaria(
        "CuentaCorriente",
        nro_cuenta="CC002",
        cbu="0004",
        alias="maria.cc",
        saldo=800.0,
        monto_maximo_descubierto=300.0
    )

    # Cliente 3: Empresa XYZ
    banco.clientes[2].crear_nueva_cuenta_bancaria(
        "CajaDeAhorro",
        nro_cuenta="CA003",
        cbu="0005",
        alias="empresa.ahorro",
        saldo=5000.0,
        monto_limite_extracciones=1000.0,
        monto_limite_transferencias=2000.0,
        cant_extracciones_disponibles=10,
        cant_transferencias_disponibles=5
    )
    banco.clientes[2].crear_nueva_cuenta_bancaria(
        "CuentaCorriente",
        nro_cuenta="CC003",
        cbu="0006",
        alias="empresa.cc",
        saldo=3000.0,
        monto_maximo_descubierto=1000.0
    )

    print("--- Simulación de Operaciones ---")
    print("\nSaldo inicial de Juan (Caja de Ahorro):", banco.clientes[0].cuentas_bancarias[0].consultar_saldo())
    print("Saldo inicial de Juan (Cuenta Corriente):", banco.clientes[0].cuentas_bancarias[1].consultar_saldo())
    print("Saldo inicial de Maria (Caja de Ahorro):", banco.clientes[1].cuentas_bancarias[0].consultar_saldo())


    # Operaciones
    print("\n--- Operaciones de Juan ---")
    # Depósito
    print("Juan deposita $200 en su Caja de Ahorro:", banco.clientes[0].cuentas_bancarias[0].depositar(200.0))
    print("Saldo de Juan (Caja de Ahorro) después del depósito:", banco.clientes[0].cuentas_bancarias[0].consultar_saldo())

    # Extracción (Caja de Ahorro)
    print("Juan intenta extraer $600 de su Caja de Ahorro (debería fallar por límite):", banco.clientes[0].cuentas_bancarias[0].extraer(600.0))
    print("Juan extrae $150 de su Caja de Ahorro:", banco.clientes[0].cuentas_bancarias[0].extraer(150.0))
    print("Saldo de Juan (Caja de Ahorro) después de la extracción:", banco.clientes[0].cuentas_bancarias[0].consultar_saldo())

    # Extracción (Cuenta Corriente)
    print("Juan extrae $700 de su Cuenta Corriente (debería permitir descubierto):", banco.clientes[0].cuentas_bancarias[1].extraer(700.0))
    print("Saldo de Juan (Cuenta Corriente) después de la extracción:", banco.clientes[0].cuentas_bancarias[1].consultar_saldo())

    print("\n--- Operaciones de Maria ---")
    # Transferencia de Maria (Caja de Ahorro) a Juan (Cuenta Corriente)
    print("Maria transfiere $300 de su Caja de Ahorro a la Cuenta Corriente de Juan:",
          banco.clientes[1].cuentas_bancarias[0].transferir(300.0, banco.clientes[0].cuentas_bancarias[1]))
    print("Saldo de Maria (Caja de Ahorro) después de la transferencia:", banco.clientes[1].cuentas_bancarias[0].consultar_saldo())
    print("Saldo de Juan (Cuenta Corriente) después de la transferencia:", banco.clientes[0].cuentas_bancarias[1].consultar_saldo())

    print("\n--- Transferencia de Empresa XYZ a Maria ---")
    # Transferencia de Empresa XYZ (Cuenta Corriente) a Maria (Caja de Ahorro)
    print("Empresa XYZ transfiere $1000 de su Cuenta Corriente a la Caja de Ahorro de Maria:",
          banco.clientes[2].cuentas_bancarias[1].transferir(1000.0, banco.clientes[1].cuentas_bancarias[0]))
    print("Saldo de Empresa XYZ (Cuenta Corriente) después de la transferencia:", banco.clientes[2].cuentas_bancarias[1].consultar_saldo())
    print("Saldo de Maria (Caja de Ahorro) después de la transferencia:", banco.clientes[1].cuentas_bancarias[0].consultar_saldo())


    print("\n\n--- Reporte Final del Banco ---")
    for cliente in banco.clientes:
        print("\n-------------------------------------")
        print(f"**Cliente:** {cliente.razon_social} (CUIT: {cliente.cuit}, Tipo: {cliente.tipo_persona}, Domicilio: {cliente.domicilio})")
        for cuenta in cliente.cuentas_bancarias:
            tipo_cuenta = "Caja de Ahorro" if isinstance(cuenta, CajaDeAhorro) else "Cuenta Corriente"
            print(f"  --- {tipo_cuenta} ---")
            print(f"    Número de Cuenta: {cuenta.nro_cuenta}")
            print(f"    Alias: {cuenta.alias}")
            print(f"    Saldo Actual: ${cuenta.consultar_saldo():.2f}")
            print("    Movimientos:")
            if not cuenta.movimientos:
                print("      (Sin movimientos)")
            for mov in cuenta.movimientos:
                print(f"      - Fecha: {mov[0]}, Tipo: {mov[1]}, Monto: ${mov[2]:.2f}, Saldo después: ${mov[3]:.2f}")
        print("-------------------------------------")

if __name__ == "__main__":
    main()