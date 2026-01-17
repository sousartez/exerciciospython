r1 = float(input('digite o primero seguimento de reta: '))
r2 = float(input('digite o segundo seguimento de reta: '))
r3 = float(input('digite o terceiro seguimento de reta: '))
if r1 == r2 == r3:
    print(f'isso dá um seguimento equilátero')
elif r1 == r2 or r1 == r3 or r3 == r2:
    print(f'isso dá um triângulo isosceles')
else:
    print(f'isso dá um triângulo escaleno')