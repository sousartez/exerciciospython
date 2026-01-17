from math import factorial
num = int(input('digite um número para calcular o seu fatorial: '))
c = num
while c > 0:
    print(f'{c}', 'X' if c != 1 else '=', end=' ')
    c -= 1
print(factorial(num), end=' ')