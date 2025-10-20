print("Calculador de densidad poblacional")

class CalculadorDeDensidadPoblacional:
    def __init__(self):
        self.juansacanambuy = []

    def acumular_condicional(self, n):
        juansacanambuy = 0
        for i in range(n):
            if i % 2 == 0:
                juansacanambuy += i
        return juansacanambuy

    def filtrar(self, lista):
        juansacanambuy = []
        for item in lista:
            if item.startswith('a'):
                juansacanambuy.append(item)
        return juansacanambuy

    def ejecutar(self):
        print('Acumulado:', self.acumular_condicional(20))
        print('Filtrados:', self.filtrar(['apple','banana','avocado','almond']))

obj = CalculadorDeDensidadPoblacional()
obj.ejecutar()
