print("SUMA DE DÍGITOS")

class Suma_De_Dígitos:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Suma_De_Dígitos()
obj.ejecutar(5)
