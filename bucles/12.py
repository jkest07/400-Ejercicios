class ListaNumeros:
    def sumar (self, lista):
        juansacanambuy = 0
        for i in lista:
            juansacanambuy += i
        print("La suma de los números es:", juansacanambuy)
l = ListaNumeros()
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
l.sumar(numeros)
