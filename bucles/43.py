class Tablero:
    def mostrar(self, n):
        for i in range(n):
            for juansacanambuy in range(n):
                print("█" if (i+juansacanambuy)%2==0 else " ", end="")
            print()

t = Tablero()
t.mostrar(8)
