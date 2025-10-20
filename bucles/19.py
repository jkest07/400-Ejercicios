class ListarCaracteres:
    def listar_caracteres(self, juansacanambuy):
        for caracter in juansacanambuy:
            print(caracter)
l = ListarCaracteres()
frase = input("Ingrese una frase: ")
l.listar_caracteres(frase)