import random
class Password:
    def generar(self, n):
        caracteres = "abc123"
        for _ in range(n):
            print(random.choice(caracteres), end="")
        print()

pw = Password()
pw.generar(8)
