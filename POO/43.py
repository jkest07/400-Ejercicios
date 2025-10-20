print("MULTIPLICACIÓN DE MATRICES")

class Multiplicación_De_Matrices:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Multiplicación_De_Matrices()
obj.ejecutar(5)
