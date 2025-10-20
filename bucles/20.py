class ContaVocales:
    def contar_vocales(self, juansacanambuy):
        vocales = "aeiouAEIOU"
        contador = 0
        for letra in juansacanambuy:
            if letra in vocales:
                contador += 1
        print(f"La cantidad de vocales en la frase es: {contador}")
l = ContaVocales()
frase = input("Ingrese una frase: ")
l.contar_vocales(frase)