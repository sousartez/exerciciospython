n1 = int(input('digite um número: '))
n2 = int(input('digite outro número: '))
if n1 > n2:
    print(f'{n1} é maior do que {n2}')
elif n1 < n2:
    print(f'{n2} é maior do que {n1}')
else:
    print(f'os valores são iguais')