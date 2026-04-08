import os
os.system ("cls || clear")

# Limpa o Terminal
# Funções com Parâmetros

def calcular_media (nota1, nota2):
    media = (nota1 + nota2) / 2
    return media

def verificar_resultados (media):
    if media >= 7:
        resultado = "Aprovado"
    else:
        resultado = "Reprovado"
    return resultado

print (" - Solicitando Resultados -")
n1 = int(input("Escreva o Primeiro Número: "))
n2 = int(input("Escreva o Segundo Número: "))

media = calcular_media (n1, n2)

resultado = verificar_resultados (media)

print ("\n= Exibindo Resultados. =")
print (f"Média: {media}")
print (f"Resultado: {resultado}")