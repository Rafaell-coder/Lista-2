# 19

produtos = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset"]
quantidades = [12, 25, 4, 3, 8]

# Consultar um produto
produto_consulta = input("Digite o nome do produto para consultar: ")
if produto_consulta in produtos:
    i = produtos.index(produto_consulta)
    print(f"Quantidade em estoque de {produto_consulta}: {quantidades[i]}")
else:
    print("Produto não encontrado.")

# Alterar a quantidade de um produto
produto_alterar = input("Digite o nome do produto para alterar a quantidade: ")
if produto_alterar in produtos:
    i = produtos.index(produto_alterar)
    nova_qtd = int(input("Digite a nova quantidade: "))
    quantidades[i] = nova_qtd
else:
    print("Produto não encontrado.")

# Listar produtos com estoque inferior a 5
print("\nProdutos com estoque inferior a 5 unidades:")
for i in range(len(produtos)):
    if quantidades[i] < 5:
        print(produtos[i])

# Produto com maior quantidade em estoque
maior_qtd = quantidades[0]
produto_maior = produtos[0]
for i in range(len(produtos)):
    if quantidades[i] > maior_qtd:
        maior_qtd = quantidades[i]
        produto_maior = produtos[i]

print(f"\nProduto com maior quantidade em estoque: {produto_maior} ({maior_qtd} unidades)")
