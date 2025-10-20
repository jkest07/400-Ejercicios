class Cuenta:
    def __init__(self):
        self.historial = ["Depósito", "Retiro", "Consulta"]
    def mostrar_historial(self):
        for juansacanambuy in self.historial:
            print(juansacanambuy)

c = Cuenta()
c.mostrar_historial()
