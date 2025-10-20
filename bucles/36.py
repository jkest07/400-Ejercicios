class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
class Biblioteca:
    def __init__(self):
        self.libros = [Libro("Python"), Libro("IA")]
    def mostrar(self):
        for juansacanambuy in self.libros:
            print(juansacanambuy.titulo)

b = Biblioteca()
b.mostrar()
