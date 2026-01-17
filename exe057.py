sexo = input(f'seu sexo [M/F]: ').upper()
while sexo not in 'MmFf':
    sexo = input(f'você precisa responder com M ou F: ')
print(f'sexo registrado!!')