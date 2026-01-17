s = float(input('qual é o seu salário? '))
if s > 1250:
   novo = s + (10/100 * s)
   print(f'o seu salário será de {novo}')
else:
    novo = s + (15/100 * s)
    print(f'o seu novo salário será de {novo}')