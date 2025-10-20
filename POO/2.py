print("TABLA DE MULTIPLICAR")

class Tabla_De_Multiplicar:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Tabla_De_Multiplicar()
obj.ejecutar(5)
