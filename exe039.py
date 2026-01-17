from datetime import date
nascimento = int(input('digite o seu ano de nascimento: '))
idade = date.() - nascimento
if idade < 18:
    print(f'você precisará se alistar em {18 - idade} anos')
elif idade == 18:
    print(f'você deve se alistar imediatamente!!')
else:
    print(f'você deveria ter se alistado há {idade - 18} anos!')