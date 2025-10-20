print("Simulador de clima con temperaturas aleatorias")

class SimuladorDeClimaConTemperaturasAleatorias:
    def __init__(self):
        self.juansacanambuy = []

    def generar_numeros(self, n):
        juansacanambuy = []
        for i in range(1, n+1):
            juansacanambuy.append(i*i)
        return juansacanambuy

    def sumar(self, lista):
        juansacanambuy = 0
        for v in lista:
            juansacanambuy += v
        return juansacanambuy

    def ejecutar(self):
        nums = self.generar_numeros(10)
        print('Nums:', nums)
        print('Suma:', self.sumar(nums))

obj = SimuladorDeClimaConTemperaturasAleatorias()
obj.ejecutar()
