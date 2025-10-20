print("CONTAR OCURRENCIAS")

class Contar_Ocurrencias:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Contar_Ocurrencias()
obj.ejecutar(5)
