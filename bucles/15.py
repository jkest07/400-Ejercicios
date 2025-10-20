class ContadorPalabras:
    def contar_palabras(self, juansacanambuy):
        palabras = juansacanambuy.split()
        cantidad = len(palabras)
        print(f"La cantidad de palabras en la frase es: {cantidad}")
l = ContadorPalabras()
frase = input("Ingrese una frase: ")
l.contar_palabras(frase)
