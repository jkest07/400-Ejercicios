print("CAJERO AUTOMÁTICO")

class Cajero_Automático:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Cajero_Automático()
obj.ejecutar(5)
