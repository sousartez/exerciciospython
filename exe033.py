v1 = int(input('digite seu primeiro valor: '))
v2 = int(input('digite seu segundo valor: '))
v3 = int(input('digite seu terceiro valor: '))
menor = v1
if v2<v1 and v2<v3:
    menor = v2
if v3<v2 and v3<v1:
    menor = v3
print(f'o menor valor é {menor}')
maior = v1
if v2>v3 and v2>v1:
    maior = v2
if v3>v2 and v3>v1:
    maior = v3
print(f'o maior valor é {maior}')