print("FILTRAR POSITIVOS")

class Filtrar_Positivos:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Filtrar_Positivos()
obj.ejecutar(5)
