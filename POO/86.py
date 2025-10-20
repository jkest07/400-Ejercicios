print("INSTRUMENTOS MUSICALES")

class Instrumentos_Musicales:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Instrumentos_Musicales()
obj.ejecutar(5)
