num = int(input('digite um número: '))
print(f'''escolha a base de conversão:
[ 1 ] para binário
[ 2 ] para octal
[ 3 ] para hexadecimal''')
opção = int(input(f'sua opcão: '))
if opção == 1:
    print(f'o número {num} convertido para binário é {bin(num)[2:]}')
elif opção == 2:
    print(f'o número {num} convertido para octal é {oct(num)[2:]}')
elif opção == 3:
    print(f'o número {num} convertido para hexadecimal é {hex(num)[2:]}')