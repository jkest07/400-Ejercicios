print("SERIE FIBONACCI")

class Serie_Fibonacci:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Serie_Fibonacci()
obj.ejecutar(5)
