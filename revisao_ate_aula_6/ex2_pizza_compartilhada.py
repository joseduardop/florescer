# Exercicio 2 - Pizza Compartilhada

pi = 3.14159 # from math import pi

raio = float(input('digite o raio da pizza, em cm: '))
pessoas = int(input('digite o numero de pessoas na mesa: '))

# as duas coordenadas vem na mesma linha, entao uso split
x1, y1 = input('digite as coordenadas x e y da pizzaria: ').split()
x1 = float(x1)
y1 = float(y1)

x2, y2 = input('digite as coordenadas x e y do cliente: ').split()
x2 = float(x2)
y2 = float(y2)

vmedia = float(input('digite a velocidade media do entregador, em km/h: '))

area = pi * raio**2
area_pessoa = area / pessoas

distancia = ((x2 - x1)**2 + (y2 - y1)**2)**(1/2)

# distancia / velocidade da o tempo em horas, x60 vira minutos
tempo = (distancia / vmedia) * 60

print(f'Área total: {area:.2f} cm²')
print(f'Área por pessoa: {area_pessoa:.2f} cm²')
print(f'Distância até o cliente: {distancia:.2f} km')
print(f'Tempo estimado de entrega: {tempo:.1f} min')
