# Exercicio Desafio b) - Taxa de Entrega

# o subtotal vem da alternativa a)
subtotal = float(input('digite o subtotal do pedido: '))

x1, y1 = input('digite as coordenadas x e y da lanchonete: ').split()
x1 = float(x1)
y1 = float(y1)

x2, y2 = input('digite as coordenadas x e y do cliente: ').split()
x2 = float(x2)
y2 = float(y2)

vmedia = float(input('digite a velocidade media do motoboy, em km/h: '))

distancia = ((x2 - x1)**2 + (y2 - y1)**2)**(1/2)

# distancia / velocidade da o tempo em horas, x60 vira minutos
tempo = (distancia / vmedia) * 60

taxa = distancia * 2.50
total = subtotal + taxa

print(f'Distância: {distancia:.2f} km')
print(f'Tempo estimado: {tempo:.1f} min')
print(f'Taxa de entrega: R$ {taxa:.2f}')
print(f'Total do pedido: R$ {total:.2f}')
