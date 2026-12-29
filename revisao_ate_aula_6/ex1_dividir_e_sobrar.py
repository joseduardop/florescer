# Exercicio 1 - Dividir e Sobrar

total = float(input('digite o valor total da compra: '))
pessoas = int(input('digite a quantidade de pessoas: '))
pago = float(input('digite o valor pago em dinheiro: '))

por_pessoa = total / pessoas
troco = pago - total

# transformo o troco em centavos pra nao dar problema com float
centavos = round(troco * 100)

moeda1 = centavos // 100
centavos = centavos % 100

moeda50c = centavos // 50
centavos = centavos % 50

moeda25c = centavos // 25
centavos = centavos % 25

print(f'Cada pessoa paga: R$ {por_pessoa:.2f}')
print(f'Troco: R$ {troco:.2f}')
print(f'Moedas de R$ 1,00: {moeda1}')
print(f'Moedas de R$ 0,50: {moeda50c}')
print(f'Moedas de R$ 0,25: {moeda25c}')
