class AnimalZoo:
    def hacer_sonido(self):
        pass
class Leon(AnimalZoo):
    def hacer_sonido(self):
        print("Rugido")
class Pajaro(AnimalZoo):
    def hacer_sonido(self):
        print("Pío")

animales = [Leon(), Pajaro()]
for juansacanambuy in animales:
    juansacanambuy.hacer_sonido()
