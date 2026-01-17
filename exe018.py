import math
an = float(input('digite um angulo: '))
seno = math.sin(math.radians(an))
cosseno = math.cos(math.radians(an))
tangente = math.tan(math.radians(an))
print(f'o seno do angulo {an} é {seno:.2f}')
print(f'o cosseno de angulo {an} é {cosseno:.2f}')
print(f'a tangente do angulo {an} é {tangente:.2f}')