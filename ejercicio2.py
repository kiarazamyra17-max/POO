class Producto:
    def __init__(self, nombre, precio):
        # __init__: Constructor que inicializa los atributos del objeto.
        self.nombre = nombre
        self.precio = precio

class Libro(Producto):
    def __init__(self, nombre, precio, autor, paginas):
        # Llamamos al constructor de la clase base (Producto)
        super().__init__(nombre, precio)
        self.autor = autor
        self.paginas = paginas
    
    def __str__(self):
        return f"Libro: '{self.nombre}' de {self.autor}. Precio: S/{self.precio:.2f}"

    def __len__(self):
        return self.paginas

libro1 = Libro("Cien Años de Soledad", 25.50, "Gabriel García Márquez", 496)

print("--- Ejercicio de Métodos Especiales ---")
print(libro1) 
print(f"El libro tiene {len(libro1)} páginas.") 
print(f"Nombre del producto: {libro1.nombre}")