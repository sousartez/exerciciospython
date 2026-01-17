n = int(input('digite um número: '))
tot = 0
for c in range(1, n + 1):
    if n % c == 0:
        tot += 1
if tot == 2:
    print('esse número é primo')
else:
    print(f'esse número não é primo')