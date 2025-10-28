# Ejercicio 1 - Clase Persona
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Persona:
    # Método constructor para inicializar los atributos
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    # Método para mostrar los datos de la persona
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)

    # Método para saber si es mayor de edad
    def es_mayor_de_edad(self):
        if self.edad >= 18:
            print(self.nombre, "es mayor de edad.")
        else:
            print(self.nombre, "no es mayor de edad.")


# Programa principal para probar la clase
nombre = input("Ingrese el nombre de la persona: ")
edad = int(input("Ingrese la edad: "))

persona1 = Persona(nombre, edad)
persona1.mostrar_datos()
persona1.es_mayor_de_edad()
