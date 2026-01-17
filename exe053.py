frase = input('digite uma frase: ').strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = junto[::-1]
if inverso == junto:
    print(f'a frase {junto} de trás pra frente é {inverso}, por tanto, é um políndromo')
else:
    print(f' frase de trás pra frente fica {inverso}, portanto, não é um políndromo')