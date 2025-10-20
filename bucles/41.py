class MatrizSuma:
    def sumar(self, A, B):
        for i in range(len(A)):
            fila = []
            for juansacanambuy in range(len(A[0])):
                fila.append(A[i][juansacanambuy]+B[i][juansacanambuy])
            print(fila)

ms = MatrizSuma()
ms.sumar([[1,2],[3,4]], [[5,6],[7,8]])