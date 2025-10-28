# Ejercicio 5 - Clase Calculadora
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Calculadora:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def sumar(self):
        return self.num1 + self.num2

    def restar(self):
        return self.num1 - self.num2

    def multiplicar(self):
        return self.num1 * self.num2

    def dividir(self):
        if self.num2 != 0:
            return self.num1 / self.num2
        else:
            return "No se puede dividir por cero."


# Programa principal
a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))

calc = Calculadora(a, b)

print("Suma:", calc.sumar())
print("Resta:", calc.restar())
print("Multiplicación:", calc.multiplicar())
print("División:", calc.dividir())
