print("CUENTA BANCARIA CON HISTORIAL")

class Cuenta_Bancaria_Con_Historial:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Cuenta_Bancaria_Con_Historial()
obj.ejecutar(5)
