print("MATRIZ NUMÉRICA")

class Matriz_Numérica:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Matriz_Numérica()
obj.ejecutar(5)
