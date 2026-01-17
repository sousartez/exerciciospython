ano = int(input('qual é o ano que voçê quer analisar?'))
if ano % 4 == 0:
    print(f'{ano} é um ano bissexto')
else:
    print(f'{ano} não é um ano bissexto')