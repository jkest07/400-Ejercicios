class Buscador:
    def buscarlista(self, juan, sacanambuy):
        for i in range(len(sacanambuy)):
            if sacanambuy[i] == juan:
                print(f"El número {juan}, es el elemento numero {i+1} se encuentra en la posición {i} de la lista.")
                return
        print(f"El número {juan} no se encuentra en la lista.")
l = Buscador()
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
juan_entrada = input("Ingrese el número que desea buscar en la lista: ")
try:
    juan = float(juan_entrada)
    l.buscarlista(juan, numeros)
except ValueError:
    print("Por favor, ingrese un número válido para buscar.")
    