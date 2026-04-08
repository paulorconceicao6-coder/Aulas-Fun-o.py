import os
os.system("cls || clear")

# Programa para ler 3 notas usando vetor e laço while

def calcular_media(notas):
    return sum(notas) / len(notas)

notas = []
indice = 0

while indice < 3:
    nota = float(input(f"Digite a nota {indice + 1}: "))
    notas.append(nota)
    indice += 1

media = calcular_media(notas)
print(f"\nNotas: {notas}")
print(f"Média: {media:.2f}")
