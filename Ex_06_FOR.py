titulo = 'Maior e menor número'
for i in range(5):
    n = int(input('Entre com um número: '))
    if i == 0:
        maior = menor = n
        continue #facultativo
    if n > maior:
        maior = n
    if n < menor:
        menor = n
print(f'O maior número é: {maior}, o menor é: {menor}')