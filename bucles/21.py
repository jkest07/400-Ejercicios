class Estudiantes:
    def __init__(self):
        self.juansacanambuy = []
    def agregar(self, nombre):
        self.juansacanambuy.append(nombre)
    def mostrar(self):
        for n in self.juansacanambuy:
            print(n)

e = Estudiantes()
while True:
    nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ")
    if nombre.lower() == 'salir':
        break
e.agregar(nombre)
e.mostrar()

