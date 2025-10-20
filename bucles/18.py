class Numero:
    def suma_digitos(selsf, juansacanambuy):
        suma = 0
        for digito in str(juansacanambuy):
            suma += int(digito)
        print("La suma de los dígitos es:", suma)
        
n = Numero()
n.suma_digitos(12345)