# 12

numeros = [2, 5, 2, 8, 5, 9, 2, 8, 10]

sem_repeticao = []
for n in numeros:
    if n not in sem_repeticao:
        sem_repeticao.append(n)

print("Lista sem repetição:", sem_repeticao)
