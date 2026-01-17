from random import randint
from time import sleep
pc = randint(0,5)
print('-=-' * 20)
print('eu vou pensar em um número de 0 a 5...')
print('-=-' * 20)
jogador = int(input(f'em qual número pensei? '))
print('processando...')
sleep(2)
if jogador == pc:
    print(f'voçê acertou!')
else:
    print(f'errou, eu pensei no {pc}')