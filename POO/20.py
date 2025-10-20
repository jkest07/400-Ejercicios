print("CONTAR VOCALES")

class Contar_Vocales:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Contar_Vocales()
obj.ejecutar(5)
