print("GESTOR DE TAREAS")

class Gestor_De_Tareas:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Gestor_De_Tareas()
obj.ejecutar(5)
