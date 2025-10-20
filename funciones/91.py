print("Calculador de resistencia en serie y paralelo")

class CalculadorDeResistenciaEnSerieYParalelo:
    def __init__(self):
        self.juansacanambuy = []

    def generar_tabla(self, num):
        juansacanambuy = []
        for i in range(1,11):
            juansacanambuy.append(num * i)
        return juansacanambuy

    def promedio(self, lista):
        juansacanambuy = 0
        for v in lista:
            juansacanambuy += v
        return juansacanambuy / len(lista) if lista else 0

    def ejecutar(self):
        t = self.generar_tabla(7)
        print('Tabla:', t)
        print('Promedio tabla:', self.promedio(t))

obj = CalculadorDeResistenciaEnSerieYParalelo()
obj.ejecutar()
