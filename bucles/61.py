print("LISTA DE COMPRAS")

class Lista_De_Compras:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Lista_De_Compras()
obj.ejecutar(5)
