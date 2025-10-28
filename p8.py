# Ejercicio 8 - Herencia de clases Cuenta, CajaAhorro y PlazoFijo
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Cuenta:
    def __init__(self, titular, cantidad):
        self.titular = titular
        self.cantidad = cantidad

    def imprimir_datos(self):
        print("Titular:", self.titular)
        print("Cantidad:", self.cantidad)


class CajaAhorro(Cuenta):
    def mostrar_info(self):
        print("=== Caja de Ahorro ===")
        self.imprimir_datos()


class PlazoFijo(Cuenta):
    def __init__(self, titular, cantidad, plazo, interes):
        super().__init__(titular, cantidad)
        self.plazo = plazo
        self.interes = interes

    def importe_interes(self):
        return self.cantidad * self.interes / 100

    def mostrar_info(self):
        print("=== Plazo Fijo ===")
        self.imprimir_datos()
        print("Plazo:", self.plazo, "días")
        print("Interés:", self.interes, "%")
        print("Importe del interés: $", self.importe_interes())


# Programa principal
caja = CajaAhorro("Ana", 3000)
plazo = PlazoFijo("Luis", 5000, 30, 5)

caja.mostrar_info()
print()
plazo.mostrar_info()
