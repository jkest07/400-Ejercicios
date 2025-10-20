class ListaCompras:
    def __init__(self):
        self.juansacanambuy = []

    def agregar_item(self, item):
        self.juansacanambuy.append(item)

    def mostrar_lista(self):
        print("Lista de Compras:")
        for item in self.juansacanambuy:
            print(f"- {item}")

l = ListaCompras()
while True:
    item = input("Ingrese un item para agregar a la lista de compras (o 'salir' para terminar): ")
    if item.lower() == 'salir':
        break
    l.agregar_item(item)
l.mostrar_lista()
