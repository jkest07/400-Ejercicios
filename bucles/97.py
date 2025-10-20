print("JUEGO DE DADOS")

class Juego_De_Dados:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Juego_De_Dados()
obj.ejecutar(5)
