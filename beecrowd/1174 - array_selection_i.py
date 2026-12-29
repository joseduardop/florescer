# 1174 - Selecao em Vetor I

# le os 100 valores, um por linha (podem ser inteiros ou reais)
a = []
for i in range(100):
    a.append(float(input()))

# so mostra as posicoes que guardam valor menor ou igual a 10
for i in range(100):
    if a[i] <= 10:
        print(f"A[{i}] = {a[i]:.1f}")
