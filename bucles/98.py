print("INVENTARIO DE TIENDA")

class Inventario_De_Tienda:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Inventario_De_Tienda()
obj.ejecutar(5)
