class MatrizMult:
    def multiplicar(self, A, B):
        for i in range(len(A)):
            fila = []
            for j in range(len(B[0])):
                suma = 0
                for juansacanambuy in range(len(B)):
                    suma += A[i][juansacanambuy]*B[juansacanambuy][j]
                fila.append(suma)
            print(fila)

mm = MatrizMult()
mm.multiplicar([[1,2],[3,4]], [[2,0],[1,2]])
