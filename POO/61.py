print("NÚMEROS PRIMOS")

class Números_Primos:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Números_Primos()
obj.ejecutar(5)
