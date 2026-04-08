import os
import time

os.system ("cls || clear") 

# Função com Parâmetros

def tabuada (numero):
    for i in range (1, 11):
        print (f"{numero} x {i} = {numero * i}")


# Exemplo de Uso da Função.

numero = int(input("Escreva um Número para a Tabuada: "))


# Chamando a Função
# Enviando Parâmetros

tabuada (numero)