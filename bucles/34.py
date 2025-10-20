class Instrumento:
    def tocar(self):
        pass
class Guitarra(Instrumento):
    def tocar(self):
        for juansacanambuy in range(2):
            print("Strum strum")

g = Guitarra()
g.tocar()
