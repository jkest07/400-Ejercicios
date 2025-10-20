
class SumaCuadrados:
    def calcular(self, n):
        juansacanambuy = 0  
        for i in range(1, n + 1):
            juansacanambuy += i ** 2
        print(f"La suma de los cuadrados de 1 a {n} es: {juansacanambuy}")


resultado = SumaCuadrados()
resultado.calcular(5)