import os
import time

os.system ("cls || clear") 

# Função com Retorno

def somar (n1, n2):
    soma = n1 + n2
    return soma

# Exemplo de Uso da Função.

n1 = int(input("Escreva o Primeiro Número: "))
n2 = int(input("Escreva o Segundo Número: "))

# Chamando a Função
# Enviando Parâmetros

resultado = somar (n1, n2)

print (f"Soma: {resultado}")