# Ejercicio 9 - Clase Persona con validaciones
# Autor: Guillermo Stevens
# Trabajo Práctico N°4a - Programación Científica

class Persona:
    def __init__(self, nombre="", edad=0, dni=""):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    # Getters y Setters
    def set_nombre(self, nombre):
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre

    def set_edad(self, edad):
        if edad >= 0:
            self.edad = edad
        else:
            print("Edad inválida")

    def get_edad(self):
        return self.edad

    def set_dni(self, dni):
        if len(dni) >= 7:
            self.dni = dni
        else:
            print("DNI inválido")

    def get_dni(self):
        return self.dni

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("DNI:", self.dni)

    def esMayorDeEdad(self):
        return self.edad >= 18


# Programa principal
p = Persona("Guillermo", 22, "40234567")
p.mostrar()
if p.esMayorDeEdad():
    print("Es mayor de edad ✅")
else:
    print("Es menor de edad ❌")
