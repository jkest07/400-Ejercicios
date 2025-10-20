print("CONTADOR DE PALABRAS")

class Contador_De_Palabras:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Contador_De_Palabras()
obj.ejecutar(5)
