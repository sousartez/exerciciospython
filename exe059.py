n1 = int(input(f'digite o primeiro número: '))
n2 = int(input(f'digite o segundo número: '))
soma = n1 + n2
mult = n1 * n2
print(f'''[ 1 ] somar
[ 2 ] multiplicar
[ 3 ] maior
[ 4 ] novos números
[ 5 ] sair do programa''')
act = int(input(f'o que deseja fazer? '))
while act != 5:
    if act == 1:
        print(soma)
    elif act == 2:
        print(mult)
    elif act == 3:
        if n1 > n2:
            print(n1)
        elif n1 < n2:
            print(n2)
        else:
            print(f'{n1} e {n2} são iguais')
    elif act == 4:
        n1 = int(input(f'digite o primeiro número: '))
        n2 = int(input(f'digite o segundo número: '))
    act = int(input(f'o que deseja fazer agora?'))
if act == 5:
    print(f'programa finalizado!!')