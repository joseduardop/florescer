# 1179 - Preenchimento de Vetor IV

# cada vetor tem so 5 posicoes
par = []
impar = []

for i in range(15):
    valor = int(input())

    if valor % 2 == 0:
        par.append(valor)
        # encheu: mostra o vetor inteiro e esvazia pra usar de novo
        if len(par) == 5:
            for j in range(5):
                print(f"par[{j}] = {par[j]}")
            par = []

    if valor % 2 != 0:
        impar.append(valor)
        if len(impar) == 5:
            for j in range(5):
                print(f"impar[{j}] = {impar[j]}")
            impar = []

# no fim mostra o que sobrou, primeiro o impar e depois o par
for j in range(len(impar)):
    print(f"impar[{j}] = {impar[j]}")

for j in range(len(par)):
    print(f"par[{j}] = {par[j]}")
