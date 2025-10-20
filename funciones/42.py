print("Calculador de áreas de figuras complejas")

class CalculadorDeAreasDeFigurasComplejas:
    def __init__(self):
        self.juansacanambuy = []

    def contar_vocales(self, texto):
        juansacanambuy = 0
        for c in texto:
            if c.lower() in 'aeiou':
                juansacanambuy += 1
        return juansacanambuy

    def invertir(self, texto):
        juansacanambuy = ''
        for c in reversed(texto):
            juansacanambuy += c
        return juansacanambuy

    def ejecutar(self):
        t = "hola mundo"
        print('Vocales:', self.contar_vocales(t))
        print('Invertido:', self.invertir(t))

obj = CalculadorDeAreasDeFigurasComplejas()
obj.ejecutar()
