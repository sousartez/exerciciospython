maior = 0
menor = 0
for c in range(1, 6):
    peso = float(input(f'{c}º peso: '))
    if c == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print(f'o maior peso citado é {maior} e o menor é {menor}')