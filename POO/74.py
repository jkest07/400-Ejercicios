print("MENÚ INTERACTIVO")

class Menú_Interactivo:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Menú_Interactivo()
obj.ejecutar(5)
