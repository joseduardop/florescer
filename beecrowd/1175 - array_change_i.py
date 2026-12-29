# 1175 - Troca em Vetor I

# le os 20 valores, um por linha
n = []
for i in range(20):
    n.append(int(input()))

# trocar o primeiro com o ultimo, o segundo com o penultimo...
# ate o decimo com o decimo primeiro eh o mesmo que inverter o vetor
n.reverse()

for i in range(20):
    print(f"N[{i}] = {n[i]}")
