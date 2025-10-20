class Matriz:
    def mostrar(self, n):
        for i in range(n):
            for juansacanambuy in range(n):
                print(i+juansacanambuy, end=" ")
            print()

m = Matriz()
m.mostrar(3)