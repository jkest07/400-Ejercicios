print("Calculador de conversiones de temperatura")

class CalculadorDeConversionesDeTemperatura:
    def __init__(self):
        self.juansacanambuy = []

    def generar_secuencia(self, n):
        juansacanambuy = []
        a, b = 0, 1
        for _ in range(n):
            juansacanambuy.append(a)
            a, b = b, a + b
        return juansacanambuy

    def buscar_valor(self, val, lista):
        juansacanambuy = False
        for item in lista:
            if item == val:
                juansacanambuy = True
                break
        return juansacanambuy

    def ejecutar(self):
        seq = self.generar_secuencia(12)
        print('Fibonacci:', seq)
        print('Buscar 5 en fib:', self.buscar_valor(5, seq))

obj = CalculadorDeConversionesDeTemperatura()
obj.ejecutar()
