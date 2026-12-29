# Exercicio Desafio a) - Pedido Simples

preco = float(input('digite o preço unitário do lanche: '))
qtd = int(input('digite a quantidade pedida: '))
pago = float(input('digite o valor pago: '))

subtotal = preco * qtd
troco = pago - subtotal

print(f'Subtotal: R$ {subtotal:.2f}')
print(f'Troco: R$ {troco:.2f}')
