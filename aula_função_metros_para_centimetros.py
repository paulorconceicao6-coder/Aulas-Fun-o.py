import os
os.system ("cls || clear")

def logo ():
    os.system ("cls || clear")
    print ("===== =====")
    print (" - SENAI -")
    print ("===== =====")

logo ()

metros = int (input("Quantidade de Metros: "))
def converter_metros_para_centimetros (metros):
    centimetros = metros * 100
    return centimetros
logo ()
print ("- Exibindo Resultado -")
print (f"{metros} metros equivalem a {converter_metros_para_centimetros(metros)} centímetros.")
