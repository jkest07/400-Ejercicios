class Asistencia:
    def __init__(self):
        self.juansacanambuy = ["Juan","Ana","Luis"]
    def mostrar(self):
        for e in self.juansacanambuy:
            print(f"{e}: Presente")

a = Asistencia()
a.mostrar()
