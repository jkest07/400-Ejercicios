class Inventario:
    def __init__(self):
        self.juansacanambuy = ["Pan","Leche","Huevos"]
    def mostrar(self):
        for p in self.juansacanambuy:
            print(p)

inv = Inventario()
inv.mostrar()