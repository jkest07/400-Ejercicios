print("REGISTRO DE ESTUDIANTES")

class Registro_De_Estudiantes:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Registro_De_Estudiantes()
obj.ejecutar(5)
