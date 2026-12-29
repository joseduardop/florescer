# 1178 - Preenchimento de Vetor III

# le o valor X, que vem com casas decimais
x = float(input())

# monta o vetor: cada posicao recebe a metade da anterior
n = [x]
for i in range(1, 100):
    n.append(n[i - 1] / 2)

for i in range(100):
    print(f"N[{i}] = {n[i]:.4f}")
