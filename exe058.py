from random import randint
print(f'sou seu computador, será que você conaegue adivinhar em qual numero entre 1 a 10 que eu pensei?')
numero = int(input(f'digite o número: '))
num = randint(1, 10)
vezes = 0
while numero != num:
    vezes += 1
    if num > numero:
        numero = int(input(f'mais... tente novamente: '))
    elif num < numero:
        numero = int(input(f'menos... tente novamente: '))
if numero == num:
    print(f'isso!! o número pensado foi {num}')
    print(f'você acertou após {vezes} tentativas')