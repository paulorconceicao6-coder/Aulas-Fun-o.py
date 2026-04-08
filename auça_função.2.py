import os
import time

os.system ("cls || clear") 

# Função com Parâmetros

def somar (n1, n2):
    soma = n1 + n2
    print (f"Soma: {soma}")

# Exemplo de Uso da Função.

primeiro_numero = int(input("Escreva o Primeiro Número: "))
segundo_numero = int(input("Escreva o Segundo Número: "))

# Chamando a Função
# Enviando Parâmetros

somar (primeiro_numero, segundo_numero)