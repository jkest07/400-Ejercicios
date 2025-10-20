class filtrarNumeros:
    def filtrar_positivos(self, juansacanambuy):
        positivos = []
        for i in juansacanambuy:
            if i > 0:
                positivos.append(i)
        print("Números positivos:", positivos)
    
    def filtrar_negativos(self, juansacanambuy):
        negativos = []
        for i in juansacanambuy:
            if i < 0:
                negativos.append(i)
        print("Números negativos:", negativos)
l = filtrarNumeros()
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
l.filtrar_positivos(numeros)
l.filtrar_negativos(numeros)