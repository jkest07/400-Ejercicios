print("SISTEMA DE VOTACIÓN")

class Sistema_De_Votación:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Sistema_De_Votación()
obj.ejecutar(5)
