# Exercicio 3 - Fila do Show

idade = int(input('digite a idade da pessoa: '))
chegada = int(input('digite o horario de chegada, em minutos: '))

# primeiro valido a entrada
# idade negativa ou horario fora do expediente derrubam o programa
valido = True
if idade < 0:
    valido = False
if chegada < 0:
    valido = False
if chegada > 180:
    valido = False

if not valido:
    print('Entrada inválida')

if valido:
    # tabela de precos por faixa etaria
    preco = 0.0
    if idade <= 12:
        preco = 20.00
    if idade > 12:
        if idade <= 17:
            preco = 35.00
    if idade > 17:
        if idade <= 59:
            preco = 60.00
    if idade >= 60:
        preco = 30.00

    # quem chegou na primeira meia hora leva 20% de desconto
    if chegada <= 30:
        preco = preco * 0.8

    print(f'R$ {preco:.2f}')
