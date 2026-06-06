class Producto:
    def __init__(self):
        self.marca = ""
        self.precio = 0.0
        
    def mostrar_datos(self):
        saludo="Hola, soy un producto."
        print(saludo)
        print(f"Marca: {self.marca}")
        print(f"Precio: {self.precio}")

producto1 = Producto()
producto1.marca = "Nike"
producto1.precio = 99.99
producto1.mostrar_datos()

