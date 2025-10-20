class Calculadora:
    def sumar(self, lista):
        juansacanambuy = 0
        for n in lista:
            juansacanambuy += n
        print("Suma total:", juansacanambuy)

calc = Calculadora()
calc.sumar([2,4,6])