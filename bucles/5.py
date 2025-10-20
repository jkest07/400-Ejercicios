class Factorial:
    def calcular_factorial(self, juanSacanambuy):
        resultado = 1
        for i in range(1, juanSacanambuy + 1):
            resultado *= i
        print(f"El factorial de {juanSacanambuy} es: {resultado}")
factorial = Factorial()
factorial.calcular_factorial(5)