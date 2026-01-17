num = int(input(f'digite um número: '))
r = int(input(f'digite a razão: '))
termos = 10
c = 1
plus = 1

print(f'os 10 primeiros termos da pa são: ')
while plus != 0:
    while c <= termos:
        print(num, end=' ')
        c += 1
        num += r
    plus = int(input(f'\nquantos números a mais deseja adicionar? '))
    termos += plus
print('FIM')
print(f'programa finalizado com {termos} termos')