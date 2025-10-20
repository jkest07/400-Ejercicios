class Votacion:
    def __init__(self):
        self.votos = ["A","B","A","C","A","B"]
    def contar(self):
        conteo = {}
        for juansacanambuy in self.votos:
            conteo[juansacanambuy] = conteo.get(juansacanambuy,0)+1
        print("Resultados:", conteo)

v = Votacion()
v.contar()