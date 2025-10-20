print("CONTADOR DE PARES E IMPARES")

class Contador_De_Pares_E_Impares:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Contador_De_Pares_E_Impares()
obj.ejecutar(5)
