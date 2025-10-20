class Notas:
    def promedio_notas(self, juanSacanambuy):
        suma = 0
        for i in range(juanSacanambuy):
            nota = float(input(f"Ingrese la nota {i + 1}: "))
            suma += nota
        promedio = suma / juanSacanambuy
        print(f"El promedio de las {juanSacanambuy} notas es: {promedio}")

   
notas = Notas()
notas.promedio_notas(4)
