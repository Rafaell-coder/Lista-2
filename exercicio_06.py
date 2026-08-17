# 6

numeros = [3, 8, 15, 22, 7, 10, 19, 4, 11, 6]

pares = 0
impares = 0

for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Quantidade de pares:", pares)
print("Quantidade de ímpares:", impares)
