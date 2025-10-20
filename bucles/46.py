import random
class Dado:
    def lanzar(self, veces):
        for _ in range(veces):
            juansacanambuy = random.randint(1,6)
            print(juansacanambuy)

d = Dado()
d.lanzar(5)
