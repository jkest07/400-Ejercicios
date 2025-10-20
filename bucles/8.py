class ParesImpares:
    def contar_pares_impares(self, juanSacanambuy):
        pares = 0
        impares = 0
        for i in range(1, juanSacanambuy + 1):
            print(i)
            if i % 2 == 0:
                pares += 1
            else:
                impares += 1
        print(f"Números pares: {pares}, Números impares: {impares}")

pares_impares = ParesImpares()
pares_impares.contar_pares_impares(10)