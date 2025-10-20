class Potencia:
    def calcular_potencia(self, base, exponente):
        resultado = 1
        for _ in range(exponente):
            resultado *= base
        print(f"{base} elevado a la {exponente} es: {resultado}")
potencia = Potencia()
potencia.calcular_potencia(2, 3)