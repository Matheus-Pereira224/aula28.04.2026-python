from operator import truediv

titulo = 'Lista par e impar'
print(f'{titulo:^30}')

i = 1
listaPar = []
listaImpar = []
while i <=10:
    n = int(input('Entre com um número inteiro: '))
    if n % 2 == 0:
        listaPar.append(n)
    else:
        listaImpar.append(n)
    i += 1
print(f'{listaPar}, pares')
print((f'{listaImpar}, impares'))

