print("VEHÍCULOS")

class Vehículos:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Vehículos()
obj.ejecutar(5)
