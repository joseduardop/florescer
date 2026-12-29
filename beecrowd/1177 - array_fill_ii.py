# 1177 - Preenchimento de Vetor II

# le o valor T
t = int(input())

# o resto da divisao por t faz a sequencia 0, 1, ..., t-1 se repetir
n = []
for i in range(1000):
    n.append(i % t)

for i in range(1000):
    print(f"N[{i}] = {n[i]}")
