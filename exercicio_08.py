# 8

nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]

nome_procurado = input("Digite um nome: ")

posicao = -1
for i in range(len(nomes)):
    if nomes[i] == nome_procurado:
        posicao = i
        break

if posicao != -1:
    print(f"{nome_procurado} está na posição {posicao}.")
else:
    print(f"{nome_procurado} não foi encontrado.")
