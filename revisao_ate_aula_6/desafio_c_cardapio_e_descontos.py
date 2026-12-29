# Exercicio Desafio c) - Cardapio e Descontos

codigo = int(input('digite o código do item: '))
qtd = int(input('digite a quantidade pedida: '))

x1, y1 = input('digite as coordenadas x e y da lanchonete: ').split()
x1 = float(x1)
y1 = float(y1)

x2, y2 = input('digite as coordenadas x e y do cliente: ').split()
x2 = float(x2)
y2 = float(y2)

vmedia = float(input('digite a velocidade media do motoboy, em km/h: '))

# tabela de precos do cardapio
preco = 0.0
if codigo == 1:
    preco = 4.00
if codigo == 2:
    preco = 4.50
if codigo == 3:
    preco = 5.00
if codigo == 4:
    preco = 2.00
if codigo == 5:
    preco = 1.50

subtotal = preco * qtd

# mesma conta da alternativa b)
distancia = ((x2 - x1)**2 + (y2 - y1)**2)**(1/2)
taxa = distancia * 2.50
total = subtotal + taxa

# fora do raio de 8 km nem chega a calcular desconto
if distancia > 8:
    print('Fora da área de entrega')

if distancia <= 8:
    # desconto progressivo por faixa de valor
    desconto = 0.0
    if total <= 20.00:
        desconto = 0.0
    if total > 20.00:
        if total <= 40.00:
            desconto = 0.05
    if total > 40.00:
        if total <= 60.00:
            desconto = 0.10
    if total > 60.00:
        desconto = 0.15

    final = total * (1 - desconto)

    print(f'R$ {final:.2f}')
