print("PRODUCTO DE ELEMENTOS")

class Producto_De_Elementos:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Producto_De_Elementos()
obj.ejecutar(5)
