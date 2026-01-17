soma = 0
soma1 = 0
for c in range(1, 7):
    ano = int(input(f'em que ano a {c}º pessoa nasceu?'))
    if ano <= 2008:
        soma += 1
    else:
        soma1 += 1
print(f'{soma} pessoas são de maior e {soma1} pessoas são de menor')
