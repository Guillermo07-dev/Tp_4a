# Ejercicio 6 - Clases Cliente y Banco
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cantidad = 0.0

    def depositar(self, monto):
        self.cantidad += monto

    def extraer(self, monto):
        if monto <= self.cantidad:
            self.cantidad -= monto
        else:
            print("No hay suficiente dinero en la cuenta de", self.nombre)

    def mostrar_total(self):
        print(self.nombre, "tiene un saldo de $", self.cantidad)


class Banco:
    def __init__(self):
        self.cliente1 = Cliente("Ana")
        self.cliente2 = Cliente("Luis")
        self.cliente3 = Cliente("María")

    def operar(self):
        self.cliente1.depositar(1000)
        self.cliente2.depositar(1500)
        self.cliente3.depositar(2000)
        self.cliente1.extraer(500)

    def deposito_total(self):
        total = (self.cliente1.cantidad +
                 self.cliente2.cantidad +
                 self.cliente3.cantidad)
        print("El total depositado en el banco es: $", total)


# Programa principal
banco = Banco()
banco.operar()
banco.deposito_total()
banco.cliente1.mostrar_total()
banco.cliente2.mostrar_total()
banco.cliente3.mostrar_total()
