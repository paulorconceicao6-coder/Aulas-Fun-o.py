import os
os.system ("cls || clear")

# Funçao com Parâmetros
def saudacao (nome):
    print (f"Olá, {nome}!")
    print ("Bem-vindo ao nosso Site.")

    # Exemplo de uso da Função

nome_visitante = input("Escreva seu Nome: ")

saudacao (nome=nome_visitante)