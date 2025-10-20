class MultiplicadorLista:
    def multiplicar(self, lista, factor):
        juansacanambuy = []
        for i in lista:
            juansacanambuy.append(i * factor)
        print("La lista multiplicada es:", juansacanambuy)  
l = MultiplicadorLista()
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
factor_entrada = input("Ingrese el factor de multiplicación: ")
try:
    factor = float(factor_entrada)
    l.multiplicar(numeros, factor)
except ValueError:
    print("Por favor, ingrese un factor válido.")

 