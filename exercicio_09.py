# 9

numeros = []
for i in range(5):
    valor = int(input(f"Digite o número {i + 1}: "))
    numeros.append(valor)

print("Lista antes da remoção:", numeros)

remover = int(input("Digite um número para remover: "))
if remover in numeros:
    numeros.remove(remover)

print("Lista depois da remoção:", numeros)
