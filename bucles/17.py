class invertir_lista:
    def invertir(self, juansacanambuy):
        invertida = []
        for i in range(len(juansacanambuy)-1, -1, -1):
            invertida.append(juansacanambuy[i])
        print("La lista invertida es:", invertida)
l = invertir_lista()
numeros = []
while True:
    entrada = input("Ingrese un número para agregar a la lista (o 'salir' para terminar): ")
    if entrada.lower() == 'salir':
        break
    try:
        numero = float(entrada)
        numeros.append(numero)
    except ValueError:
        print("Por favor, ingrese un número válido.")
l.invertir(numeros)
