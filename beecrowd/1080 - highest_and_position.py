# 1080 - Maior e Posicao

# le os 100 valores, um por linha
valores = []
for i in range(100):
    valores.append(int(input()))

# o max acha o maior valor e o index acha onde ele esta
maior = max(valores)

# a posicao aqui conta a partir do 1, mas o indice da lista comeca no 0
posicao = valores.index(maior) + 1

print(maior)
print(posicao)
