class Cuadrados:
    def mostrar_cuadrados(self, juanSacanambuy):
        for i in range(1, juanSacanambuy + 1):
            print(f"El cuadrado de {i} es {i ** 2}")
cuadrados = Cuadrados()
cuadrados.mostrar_cuadrados(6)
