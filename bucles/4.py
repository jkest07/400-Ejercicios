class Fibonacci:
    def generar_fibonacci(self, juanSacanambuy):
        a, b = 0, 1
        for _ in range(juanSacanambuy):
            print(a)
            a, b = b, a + b
fibonacci = Fibonacci()
fibonacci.generar_fibonacci(10)