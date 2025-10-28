# Ejercicio 3 - Clase Persona con método cumpleaños
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)

    def cumpleaños(self):
        self.edad += 1  # Aumenta la edad en 1
        print("¡Feliz cumpleaños,", self.nombre + "!")
        print("Ahora tienes", self.edad, "años.")


# Programa principal
nombre = input("Ingrese el nombre: ")
edad = int(input("Ingrese la edad: "))

p1 = Persona(nombre, edad)
p1.mostrar()
p1.cumpleaños()
