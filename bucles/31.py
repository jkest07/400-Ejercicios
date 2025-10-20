class FiguraBase:
    def area(self):
        pass
class Cuadrado(FiguraBase):
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado**2

figs = [Cuadrado(3), Cuadrado(5)]
for juansacanambuy in figs:
    print("Área:", juansacanambuy.area())
