# 14

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

quadrados = [n ** 2 for n in numeros]
pares = [n for n in numeros if n % 2 == 0]
maiores_que_5 = [n for n in numeros if n > 5]

print("Quadrados:", quadrados)
print("Pares:", pares)
print("Maiores que 5:", maiores_que_5)
