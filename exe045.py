import random
print(f'vamos começar o jogo!!')
pessoa = input('faça a sua jogada: ')
pc = random.choice(['pedra', 'papel', 'tesoura'])
print(f'joguei {pc}')
if pessoa in ['pedra', 'papel', 'tesoura']:
    if pessoa == pc:
        print(f'EMPATE')
    elif pessoa == 'pedra' and pc == 'tesoura' or pessoa == 'papel' and pc == 'pedra' or pessoa == 'tesoura' and pc == 'papel':
        print(f'você venceu!!')
    else:
        print(f'você perdeu!!')
else:
    print(f'você deve jogar PEDRA PAPEL ou TESOURA')