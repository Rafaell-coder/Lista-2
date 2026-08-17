# 20

vendas = [1250, 980, 1430, 2100, 1750, 890, 1620]

total = 0
for v in vendas:
    total += v

media = total / len(vendas)

maior = vendas[0]
menor = vendas[0]
for v in vendas:
    if v > maior:
        maior = v
    if v < menor:
        menor = v

dias_acima = 0
for v in vendas:
    if v > media:
        dias_acima += 1

percentual_acima = (dias_acima / len(vendas)) * 100

print(f"Total vendido na semana: {total}")
print(f"Média diária: {media:.2f}")
print(f"Maior venda: {maior}")
print(f"Menor venda: {menor}")
print(f"Dias acima da média: {dias_acima}")
print(f"Percentual de dias acima da média: {percentual_acima:.2f}%")
