print("CALCULADORA REPETITIVA")

class Calculadora_Repetitiva:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Calculadora_Repetitiva()
obj.ejecutar(5)
