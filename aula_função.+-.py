import os
os.system ("cls || clear")

def logo ():
    print ("===== =====")
    print (" - SENAI -")
    print ("===== =====")
    
def somar (a, b):
    return a + b

def subtracao (a, b):
    return a - b

def multiplicacao (a, b):
    return a * b

def divisao (a, b):
    return a / b

logo ()
print ("- Solicitando Dados -")
num1 = int (input("Digite o primeiro número: "))
num2 = int (input ("Digite o segundo número: "))

soma = somar (num1, num2)
subtracao = subtracao (num1, num2)
multiplicacao = multiplicacao (num1, num2)
divisao = divisao (num1, num2)

logo ()
print ("- Exibindo Resultado -")
print (f"Soma: {soma}")
print (f"Subtração: {subtracao}")
print (f"Multiplicação: {multiplicacao}")
print (f"Divisão: {divisao}")
print (f"Divisão: {divisao}")