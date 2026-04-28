titulo = 'Cadastrode uma lista'
print(f'{titulo:^30}')

#lista vazia
numeros = []
#cadastro com while True / break
while True:
    n = int(input('Entre com um número ou zero par sair: '))
    if n == 0:
        break
    numeros.append(n)
print(numeros)
#Imprimir a coleção com os elementos lado a lado
#exemplo: 8, 4, 6, 7,
for item in numeros:
    print(item, end=', ')