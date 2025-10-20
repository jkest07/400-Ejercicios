class Tienda:
    def __init__(self):
        self.productos = {"Pan":10,"Leche":5}
    def mostrar(self):
        for p, juansacanambuy in self.productos.items():
            print(p, "→", juansacanambuy)

t = Tienda()
t.mostrar()