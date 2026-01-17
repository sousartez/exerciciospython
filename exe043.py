altura = float(input('qual é a sua altura? '))
peso = float(input('qual é o seu peso? '))
imc = peso / (altura ** 2)
print(f'seu imc é {imc:.0f}')
if imc < 18.5:
    print(f'você está abaixo do peso')
elif 25 > imc >= 18.5:
    print(f'você está no peso ideal')
elif 30 > imc >= 25:
    print(f'você está em sobrepeso')
elif 40 > imc >= 30:
    print(f'você está em obesidade')
elif imc >= 40:
    print(f'você está em obesidade mórbida')