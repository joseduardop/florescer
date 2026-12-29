# 1180 - Menor e Posicao

# le o tamanho do vetor (o split ja pega todos, mas a linha tem que ser lida)
n = int(input())

# os n valores vem todos na mesma linha
x = []
for valor in input().split():
    x.append(int(valor))

# o min acha o menor valor e o index acha onde ele esta
menor = min(x)

# aqui a posicao comeca no 0, igual ao indice da lista
posicao = x.index(menor)

print(f"Menor valor: {menor}")
print(f"Posicao: {posicao}")
