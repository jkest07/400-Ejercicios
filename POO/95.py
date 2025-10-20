print("TABLERO DE AJEDREZ")

class Tablero_De_Ajedrez:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Tablero_De_Ajedrez()
obj.ejecutar(5)
