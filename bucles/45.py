class Curso:
    def __init__(self):
        self.notas = {"Juan":[4.0,5.0], "Ana":[3.5,4.2]}
    def mostrar(self):
        for nombre, lista in self.notas.items():
            juansacanambuy = sum(lista)/len(lista)
            print(nombre, juansacanambuy)

c = Curso()
c.mostrar()
