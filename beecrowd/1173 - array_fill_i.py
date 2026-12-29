# 1173 - Preenchimento de Vetor I

# le o valor que vai na primeira posicao
v = int(input())

# monta o vetor: cada posicao recebe o dobro da anterior
n = [v]
for i in range(1, 10):
    n.append(n[i - 1] * 2)

for i in range(10):
    print(f"N[{i}] = {n[i]}")
