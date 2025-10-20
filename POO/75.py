print("ADIVINA EL NÚMERO")

class Adivina_El_Número:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Adivina_El_Número()
obj.ejecutar(5)
