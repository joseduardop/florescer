# 1172 - Substituicao em Vetor I

# le os 10 valores, um por linha
x = []
for i in range(10):
    x.append(int(input()))

# lista eh mutavel: da pra trocar o valor direto pelo indice
# todo valor nulo ou negativo vira 1
for i in range(10):
    if x[i] <= 0:
        x[i] = 1

for i in range(10):
    print(f"X[{i}] = {x[i]}")
