print("GENERADOR DE CONTRASEÑAS")

class Generador_De_Contraseñas:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Generador_De_Contraseñas()
obj.ejecutar(5)
