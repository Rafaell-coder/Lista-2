# 7

numeros = []
for i in range(8):
    valor = int(input(f"Digite o número {i + 1}: "))
    numeros.append(valor)

alvo = int(input("Digite um número para pesquisar: "))

encontrado = False
for n in numeros:
    if n == alvo:
        encontrado = True
        break

if encontrado:
    print(f"O número {alvo} está na lista.")
else:
    print(f"O número {alvo} não está na lista.")
