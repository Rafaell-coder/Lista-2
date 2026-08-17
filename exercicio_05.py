# 5

numeros = [23, 5, 67, 12, 89, 3, 45, 10]

maior = numeros[0]
menor = numeros[0]

for n in numeros:
    if n > maior:
        maior = n
    if n < menor:
        menor = n

print("Maior valor:", maior)
print("Menor valor:", menor)
