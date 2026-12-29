# 1176 - Fibonacci em Vetor

# monta a lista de fibonacci uma vez so, do fib(0) ate o fib(60)
fib = [0, 1]
for i in range(2, 61):
    fib.append(fib[i - 1] + fib[i - 2])

# le quantos casos de teste vao vir
t = int(input())

# pra cada caso, eh so consultar a lista
for caso in range(t):
    n = int(input())
    print(f"Fib({n}) = {fib[n]}")
