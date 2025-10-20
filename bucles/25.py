class Cajero:
    def __init__(self, saldo):
        self.saldo = saldo
    def retirar(self, juansacanambuy):
        if juansacanambuy <= self.saldo:
            self.saldo -= juansacanambuy
        print("Saldo restante:", self.saldo)
cajero = Cajero(1000)
while True:
    monto = int(input("Ingrese el monto a retirar (0 para salir): "))
    if monto == 0:
        break
cajero.retirar(monto)
    