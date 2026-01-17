soma = 0
maioridadehomem = 0
nomevelho = ''
muienova = 0
for c in range(1, 5):
    print(f'{c}º PESSOA')
    print(f'-=' * 10)
    nome = input(f'NOME: ')
    idade = int(input(f'IDADE: '))
    soma += idade
    sexo = input(f'SEXO [M/F]: ').upper()

    if c == 1 and sexo in 'Mm':
        maioridadehomem = idade
        nomevelho = nome
    elif sexo in 'Mn' and idade > maioridadehomem:
        maioridadehomem = idade
        nomevelho = nome

    if sexo in 'Ff' and idade < 20:
        muienova += 1

print(f'a média das idades é {soma / c}')
print(f'o nome do homem mais velho é {nomevelho} com seus {maioridadehomem} anos')
print(f'e tem {muienova} mulheres com menos de 20 anos')