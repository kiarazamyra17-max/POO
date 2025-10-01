# Clase padre
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        return "Hace un sonido"

# Clase hija
class Perro(Animal):
    def hablar(self):
        return f"{self.nombre} dice: ¡Guau!"

# Clase hija
class Gato(Animal):
    def hablar(self):
        return f"{self.nombre} dice: ¡Miau!"

# Crear objetos de las clases hijas
perro = Perro("Firulais")
gato = Gato("Mishifus")

print(perro.hablar())  # Firulais dice: ¡Guau!
print(gato.hablar())   # Misu dice: ¡Miau!
