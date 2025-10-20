print("SIMULADOR DE CARRERA")

class Simulador_De_Carrera:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Simulador_De_Carrera()
obj.ejecutar(5)
