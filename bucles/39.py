class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
class Escuela:
    def __init__(self):
        self.lista = [Estudiante("Juan"), Estudiante("Ana")]
    def mostrar(self):
        for juansacanambuy in self.lista:
            print(juansacanambuy.nombre)

esc = Escuela()
esc.mostrar()
