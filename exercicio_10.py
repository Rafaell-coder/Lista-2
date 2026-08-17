# 10

numeros = [18, 5, 12, 3, 20, 7, 9]
print("Lista original:", numeros)

crescente = sorted(numeros)
print("Ordem crescente:", crescente)

decrescente = sorted(numeros, reverse=True)
print("Ordem decrescente:", decrescente)

# Diferença entre sort() e sorted():
# - sorted(lista) cria e retorna uma NOVA lista ordenada, mantendo a lista
#   original intacta.
# - lista.sort() ordena a lista ORIGINAL "in-place" (no próprio lugar),
#   sem criar uma nova lista, e não retorna nada (retorna None).
