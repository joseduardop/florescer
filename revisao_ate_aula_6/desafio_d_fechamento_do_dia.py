# Exercicio Desafio d) - Fechamento do Dia

n = int(input('digite a quantidade de pedidos do dia: '))

# acumuladores: tudo é calculado em uma passada só
faturamento = 0.0
maior = 0.0
posicao = 0
com_desconto = 0

for i in range(n):
    valor = float(input('digite o valor do pedido: '))

    faturamento = faturamento + valor

    # acima de R$ 20,00 significa que o pedido caiu em alguma faixa de desconto
    if valor > 20.00:
        com_desconto = com_desconto + 1

    # o primeiro pedido vira o maior por enquanto, dai vou comparando
    if i == 0:
        maior = valor
        posicao = 1
    if valor > maior:
        maior = valor
        posicao = i + 1

print(f'Faturamento do da: R$ {faturamento:.2f}')
print(f'Maior pedido: R$ {maior:.2f} (posição {posicao})')
print(f'Pedidos com desconto: {com_desconto}')
