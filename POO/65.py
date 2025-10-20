print("BÚSQUEDA EN LISTA")

class Búsqueda_En_Lista:
    def ejecutar(self, n):
        juansacanambuy = 0
        for i in range(1, n + 1):
            juansacanambuy += i
        print("Resultado:", juansacanambuy)

obj = Búsqueda_En_Lista()
obj.ejecutar(5)
