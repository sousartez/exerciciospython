soma = 0
cont = 0
for c in range(1, 7):
    n = int(input(f'digite o {c}º valor: '))
    if n % 2 == 0:
        soma += n
        cont += 1
print(f'você informou {cont} numeros pares e o valor da soma dos pares é {soma}')