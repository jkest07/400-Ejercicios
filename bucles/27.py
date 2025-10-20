class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre
    def mostrar(self):
        for juansacanambuy in range(3):
            print(f"{self.nombre} trabajando...")

e = Empleado("Carlos")
e.mostrar()