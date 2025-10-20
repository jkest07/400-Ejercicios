print("CONVERSIÓN DE TEMPERATURA")

class Conversión_De_Temperatura:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Conversión_De_Temperatura()
obj.ejecutar(5)
