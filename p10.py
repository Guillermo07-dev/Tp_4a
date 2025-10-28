# Ejercicio 10 - Clase Cuenta con ingreso y retiro
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Cuenta:
    def __init__(self, titular, cantidad=0.0):
        self.titular = titular
        self.cantidad = cantidad

    def mostrar(self):
        print("Titular:", self.titular)
        print("Cantidad actual:", self.cantidad)

    def ingresar(self, monto):
        if monto > 0:
            self.cantidad += monto
        else:
            print("No se puede ingresar un monto negativo.")

    def retirar(self, monto):
        self.cantidad -= monto  # Puede quedar en negativo


# Programa principal
c1 = Cuenta("Ana", 1000)
c1.mostrar()

c1.ingresar(500)
c1.retirar(200)
c1.mostrar()
