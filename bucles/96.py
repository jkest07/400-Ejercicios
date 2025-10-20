print("CURSO CON NOTAS")

class Curso_Con_Notas:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Curso_Con_Notas()
obj.ejecutar(5)
