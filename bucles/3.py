class Sumatoria:
    def sumar_hasta(self, juanSacanambuy):
        suma = 0
        for i in range(1, juanSacanambuy + 1):
            suma += i
        print(f"La suma desde 1 hasta {juanSacanambuy} es: {suma}")
sumatoria = Sumatoria()
sumatoria.sumar_hasta(3)