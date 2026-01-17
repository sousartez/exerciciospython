num = int(input('digite um número: '))
r = int(input('digite a razão: '))
c = 1
print(f'os 10 primeiros termos da PA são:', end='  ')
plus = 1
total = 10
while plus != 0:
    while c <= total:
        print(num, end='  ')
        num += r
        c += 1
    plus = int(input(f'\nquantos números a mais deseja mostrar? '))
    total += plus
print('FIM')
print(f'o total de termos mostrados foi {total}')