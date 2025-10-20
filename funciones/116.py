print("Simulador de reacciones químicas (texto)")

class SimuladorDeReaccionesQuimicasTexto:
    def __init__(self):
        self.juansacanambuy = []

    def matriz_identidad(self, n):
        juansacanambuy = []
        for i in range(n):
            fila = []
            for j in range(n):
                fila.append(1 if i==j else 0)
            juansacanambuy.append(fila)
        return juansacanambuy

    def trasponer(self, mat):
        juansacanambuy = []
        for j in range(len(mat[0])):
            fila = []
            for i in range(len(mat)):
                fila.append(mat[i][j])
            juansacanambuy.append(fila)
        return juansacanambuy

    def ejecutar(self):
        m = self.matriz_identidad(4)
        print('Matriz identidad:', m)
        print('Traspuesta:', self.trasponer(m))

obj = SimuladorDeReaccionesQuimicasTexto()
obj.ejecutar()
