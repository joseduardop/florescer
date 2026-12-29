# Exercicio 4 - Boletim da Turma

n = int(input('digite a quantidade de alunos: '))

# acumuladores: tudo é calculado em uma passada só
soma = 0.0
aprovados = 0
reprovados = 0
maior = 0.0
posicao = 0

for i in range(n):
    nota = float(input('digite a nota do aluno: '))

    soma = soma + nota

    if nota >= 6.0:
        aprovados = aprovados + 1
    if nota < 6.0:
        reprovados = reprovados + 1

    # a primeira nota vira a maior por enquanto, dai vou comparando
    if i == 0:
        maior = nota
        posicao = 1
    if nota > maior:
        maior = nota
        posicao = i + 1

media = soma / n

print(f'Média da turma: {media:.2f}')
print(f'Aprovados: {aprovados}')
print(f'Reprovados: {reprovados}')
print(f'Maior nota: {maior} (posição {posicao})')
