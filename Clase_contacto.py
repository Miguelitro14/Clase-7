class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def __str__(self):
        return f"{self.nombre} - {self.telefono} - {self.correo}"
        

contacto1 = Contacto("Miguel", "0969052441", "mbaque@gmail.com")
print(contacto1)

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f"{self.nombre} - {self.precio} - {self.stock}"
        

producto1 = Producto("zapatos", "50", "10")
print(producto1)
producto2 = Producto("camisetas", "40", "5")
print(producto2)

# Actualizar stock
producto1.stock = "20"
print(producto1)
producto2.stock = "80"
print(producto2)






