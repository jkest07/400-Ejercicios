print("CUADRADOS DE NÚMEROS")

class Cuadrados_De_Números:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Cuadrados_De_Números()
obj.ejecutar(5)
