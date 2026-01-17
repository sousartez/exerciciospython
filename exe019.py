from random import choice
a1 = str(input('primeiro aluno: '))
a2 = str(input('segundo aluno: '))
a3 = str(input('terceiro aluno: '))
a4 = str(input('quarto aluno: '))
print(f'o aluno escolhido será {choice([a1, a2, a3, a4])}')