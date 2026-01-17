v = float(input('qual é a velocidade do carro? '))
multa = 7 * (v - 80)
if v <= 80:
    print(f'pode ir em segurança!')
else:
    print(f'voçê foi multado em {multa} por exeder a velocidade máxima da guia de 80mk/h')