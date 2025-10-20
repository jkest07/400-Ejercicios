class Tareas:
    def __init__(self):
        self.lista = []
    def agregar(self, tarea):
        self.lista.append(tarea)
    def mostrar(self):
        for juansacanambuy in self.lista:
            print(juansacanambuy)

t = Tareas()
t.agregar("Estudiar")
t.agregar("Ejercitar")
t.mostrar()
