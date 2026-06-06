class Persona:
    def __init__(self):
        self.nombre = ""
        self.edad = 0
    
    def saludar(self):
        print("Hola, soy una persona.")


persona1 = Persona()
persona1.nombre = "Juan"
persona1.edad = 30

print(persona1.nombre)
print(persona1.edad)
persona1.saludar()


persona2 = Persona()
print(persona2.nombre)  # Esto imprimirá una cadena vacía porque el atributo 'nombre' no ha sido asignado
persona2.saludar()

