print("INVERTIR LISTA")

class Invertir_Lista:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Invertir_Lista()
obj.ejecutar(5)
