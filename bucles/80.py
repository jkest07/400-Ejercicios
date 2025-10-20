print("CONTROL DE ASISTENCIA")

class Control_De_Asistencia:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Control_De_Asistencia()
obj.ejecutar(5)
