# Ejercicio 2 - Clase Alumno
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Alumno:
    # Constructor para inicializar los atributos
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # Método para mostrar los datos del alumno
    def mostrar_datos(self):
        print("Nombre del alumno:", self.nombre)
        print("Nota:", self.nota)

    # Método para indicar si aprobó o no
    def resultado(self):
        if self.nota >= 6:
            print(self.nombre, "ha aprobado ✅")
        else:
            print(self.nombre, "no ha aprobado ❌")


# Programa principal
nombre = input("Ingrese el nombre del alumno: ")
nota = float(input("Ingrese la nota: "))

alumno1 = Alumno(nombre, nota)
alumno1.mostrar_datos()
alumno1.resultado()
