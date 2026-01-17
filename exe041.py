ano = int(input('digite seu ano de nascimento: '))
idade = 2025 - ano
print(idade)
if idade <= 9:
    print(f'atleta mirim')
elif 15 > idade > 9:
    print(f'atleta infantil')
elif idade > 14 and idade < 20:
    print(f'atleta junior')
elif idade > 19 and idade < 26:
    print(f'atleta sênior')
elif idade > 25:
    print('atleta master')