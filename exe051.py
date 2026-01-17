print('OS 10 PRIMEIROS TERMOS DA PA')
print('-=' * 30)
soma = 0
num = int(input('digite o primero número: '))
r = int(input('digite a razão: '))
décimo = num + (10 - 1) * r
for c in range(num, décimo + r, r):
    print(c, end=' - ')
print('ACABOU')