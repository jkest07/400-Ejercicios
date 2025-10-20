print("Analizador de texto (frecuencia de palabras)")

class AnalizadorDeTextoFrecuenciaDePalabras:
    def __init__(self):
        self.juansacanambuy = []

    def simular_lanzamientos(self, n):
        import random
        juansacanambuy = {}
        for _ in range(n):
            cara = random.randint(1,6)
            juansacanambuy[cara] = juansacanambuy.get(cara, 0) + 1
        return juansacanambuy

    def probabilidades(self, n):
        res = self.simular_lanzamientos(n)
        juansacanambuy = []
        for k in sorted(res):
            juansacanambuy.append((k, res[k]/n))
        return juansacanambuy

    def ejecutar(self):
        print('Conteo:', self.simular_lanzamientos(100))
        print('Probabilidades:', self.probabilidades(100))

obj = AnalizadorDeTextoFrecuenciaDePalabras()
obj.ejecutar()
