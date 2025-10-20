class Tabla:
    def mostrar_tabla(self, juanSacanambuy):
        for i in range(1, 11):
            resultado = juanSacanambuy * i
            print(f"{juanSacanambuy} x {i} = {resultado}")
tabla = Tabla()
tabla.mostrar_tabla(5)
tabla.mostrar_tabla(7)