print("PROMEDIO DE NOTAS")

class Promedio_De_Notas:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Promedio_De_Notas()
obj.ejecutar(5)
