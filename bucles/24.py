class JuegoAdivina:
    def jugar(self, secreto):
        juansacanambuy = 0
        while juansacanambuy != secreto:
            juansacanambuy += 1
        print("Adivinado:", juansacanambuy)

j = JuegoAdivina()
j.jugar(10)