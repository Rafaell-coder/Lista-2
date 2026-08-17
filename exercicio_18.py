# 18

numeros = [2, 3, 2, 5, 3, 2]

frequencia = {}
for n in numeros:
    if n in frequencia:
        frequencia[n] += 1
    else:
        frequencia[n] = 1

for chave, valor in frequencia.items():
    print(f"{chave} aparece {valor} vez(es)")
