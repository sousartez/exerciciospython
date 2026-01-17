n1 = float(input('qual é a sua primeira nota: '))
n2 = float(input('qual é a sua segunda nota: '))
média = (n1 + n2) / 2
print(f'sua média é {média}')
if média < 5:
    print(f'REPROVADO')
elif média > 7:
    print(f'APROVADO')
elif média >= 5 and média < 7:
    print(f'RECUPERAÇÃO')