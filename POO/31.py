print("FIGURAS (HERENCIA)")

class Figuras_Herencia:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Figuras_Herencia()
obj.ejecutar(5)
