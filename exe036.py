c = float(input(f'digite o valor do casa: '))
s = float(input(f'o seu salário: '))
a = float(input(f'em quantos anos voçê quer pagar: '))
prestação = c / (a * 12)
if prestação <= 30/100 * s:
    print(f'para pagar uma casa de {c} em {a} anos você vai precisar de {prestação}, concedido!')
else:
    print(f'para pagar uma casa de {c} em {a} anos você vai precisar de {prestação}, rejeitado'