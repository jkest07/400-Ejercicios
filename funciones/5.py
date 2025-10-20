print("Registro y control de notas estudiantiles")

class RegistroYControlDeNotasEstudiantiles:
    def __init__(self):
        self.juansacanambuy = []

    def generar_primos(self, n):
        juansacanambuy = []
        for num in range(2, n+1):
            es_primo = True
            for i in range(2, int(num**0.5)+1):
                if num % i == 0:
                    es_primo = False
                    break
            if es_primo:
                juansacanambuy.append(num)
        return juansacanambuy

    def suma_primos(self, n):
        juansacanambuy = 0
        for p in self.generar_primos(n):
            juansacanambuy += p
        return juansacanambuy

    def ejecutar(self):
        print('Primos hasta 50:', self.generar_primos(50))
        print('Suma primos hasta 50:', self.suma_primos(50))

obj = RegistroYControlDeNotasEstudiantiles()
obj.ejecutar()
