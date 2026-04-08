import os
os.system ("cls || clear")

def inflacionar (preco):
    if preco >= 100:
        resultado = preco * 1.20
    else:
        resultado = preco * 1.10
    return resultado

print (" - Solicitando Preço -")
preco_produto = float (input("Digite o preço do produto: "))

preco_final = inflacionar (preco_produto)

print ("\n- Exibindo Resultado -")

print (f"O preço final do produto é: R$ {preco_final}")
