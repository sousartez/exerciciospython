s1 = float(input(f'digite o segimento de reta 1: '))
s2 = float(input(f'digite o segimento de reta 2: '))
s3 = float(input(f'digite o segimento de reta 3: '))
if s1 < s2 + s3 and s2 < s1 + s3 and s3 < s1 + s2:
    print(f'esses seguimentos formam um triângulo')
else:
    print(f'esses seguimentos não formam um triângulo')