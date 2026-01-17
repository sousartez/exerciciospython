valor = float(input('qual é o valor a ser pago pelo produto?'))
print(f'[ 1 ] para pagamento à vista')
print(f'[ 2 ] para à vista no cartão')
print(f'[ 3 ] para até 2 vezes no cartão')
print(f'[ 4 ] para 3 vezes ou mais no cartão')
resposta = int(input(f'qual é a forma de pagamento? '))
if resposta == 1:
    print(f'o valor com 10% de desconto é {valor - (10/100 * valor)}')
elif resposta == 2:
    print(f'o valor com 5% de desconto é {(5/100 * valor) - valor}')
elif resposta == 3:
    print(f'o valor a ser pago será de {valor}')
elif resposta == 4:
    parcela = int(input(f'quantas vezes você quer parcelar?'))
    total = 20/100 * parcela
    print(f'sua compra foi parcelada em {parcela} vezes de {(valor / parcela) + total}$')