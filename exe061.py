num = int(input('digite um número: '))
r = int(input('digite a razão: '))
c = 1
print(f'os 10 primeiros termos da PA são:', end='  ')
while c <= 10:
    print(num, end='  ')
    num += r
    c += 1