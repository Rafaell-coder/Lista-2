# 13

numeros = []
for i in range(10):
    valor = float(input(f"Digite o número {i + 1}: "))
    numeros.append(valor)

soma = 0
for n in numeros:
    soma += n
media = soma / len(numeros)

print(f"Média: {media:.2f}")
print("Valores acima da média:")
for n in numeros:
    if n > media:
        print(n)
