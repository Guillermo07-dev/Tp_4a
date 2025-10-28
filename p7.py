# Ejercicio 7 - Clases Universidad, Carrera y Estudiante
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Universidad:
    def __init__(self, nombre):
        self.nombre = nombre


class Carrera:
    def __init__(self, especialidad):
        self.especialidad = especialidad


class Estudiante:
    def __init__(self, nombre, edad, universidad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.universidad = universidad
        self.carrera = carrera

    def mostrar_datos(self):
        print("Nombre del estudiante:", self.nombre)
        print("Edad:", self.edad)
        print("Universidad:", self.universidad.nombre)
        print("Carrera:", self.carrera.especialidad)


# Programa principal
uni = Universidad("IPET 1308")
carrera = Carrera("Analista de Sistemas de Computación")
est = Estudiante("Guillermo", 22, uni, carrera)
est.mostrar_datos()
