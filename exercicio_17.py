# 17

numeros = [15, 42, 8, 42, 23, 7, 31, 42]

maior = float('-inf')
segundo_maior = float('-inf')

for n in numeros:
    if n > maior:
        segundo_maior = maior
        maior = n
    elif n > segundo_maior and n < maior:
        segundo_maior = n

print("Maior valor:", maior)
print("Segundo maior valor distinto:", segundo_maior)
