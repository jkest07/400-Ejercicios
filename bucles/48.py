import random


class Loteria:
    def jugar(self):
        juansacanambuy = [random.randint(1,20) for _ in range(5)]
        print("Números ganadores:", juansacanambuy)

l = Loteria()
l.jugar()
