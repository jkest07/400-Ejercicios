print("LISTAR CARACTERES")

class Listar_Caracteres:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Listar_Caracteres()
obj.ejecutar(5)
