frase = str(input('digite uma frase: ')).strip().lower()
print(f'a letra A aparece {frase.count('a')} vezes na frase')
print(f'o primeiro A aparece na posição {frase.find('a')+1}')
print(f'o ultimo A aparece na posição {frase.rfind("a")+1} ')