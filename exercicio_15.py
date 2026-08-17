# 15

nomes = ["Ana", "Bruno", "Carlos", "Daniel", "Eduarda"]
notas = [7.5, 4.0, 8.2, 5.9, 9.0]

for i in range(len(nomes)):
    situacao = "Aprovado" if notas[i] >= 6 else "Reprovado"
    print(f"{nomes[i]} - Nota: {notas[i]} - {situacao}")
