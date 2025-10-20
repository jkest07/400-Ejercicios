class Primos:
    def mostrar_primos(self, juanSacanambuy):
        for num in range(2, juanSacanambuy + 1):
            print(f"Evaluando si {num} es primo...")
            es_primo = True
            for i in range(2, int(num**0.5) + 1):
                if num % i == 0:
                    es_primo = False
                    break
            if es_primo:
                print(num)
primos = Primos()
primos.mostrar_primos(10)