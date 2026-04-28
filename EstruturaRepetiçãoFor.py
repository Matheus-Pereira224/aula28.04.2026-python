#Outra estrutura de repetição que serve para
#quando sabemos de antemão quantas repetições vamos ter
#FOR
#-->percorre ELEMENTOS ITERAVEIS

titulo = 'Estrutura Repetição FOR'
print(f'{titulo:^30}')
titulo = 'TABUADA'
print(f'{titulo:^30}')
#enquanto while nos temos que controlar o contador
#o for faz isso de maneira automatica
n = int(input('Entre com um número inteiro para a tabuada: '))
for numero in (1,2,3,4,5,6,7,8,9,10): #numero representa um contador
    tabuada = n * numero
    print(f'{n} X {numero} = {tabuada}')

#existe uma maneira de abreviar essa lista de numeros
#é o comando RANGE
#RANGE nada mais é que um gerador de numeros de um intervalo
#1a maneira de uso é passar quantidade de númeors necessarios
print('Gerando 5 números')
for i in range(5):
    print(i)
print('\n')
for i in range(5):
    print(i+1)
#sera que o range pode gerar os números a partir de um número escolhido?
#por exemplo a partir do 1
#2a maneira - passando pelo ínicio e final
print('Gerando 5 números a partir de um ínicio')
for i in range(1,6):
    print(i)
print('\n')
for i in range(1,5+1):
    print(i)
#existe mais um parametro para o RANGE
#o ultimo parametro chamado de incremento ou pulo
print('Gerendo a partir de um inicio e com um pulo de 2, até o 5')
for i in range(1, 5+1, 2):
    print(i)

print('\n')
for i in range(1,11):
    tabuada = n * i
    print(f'{n} X {i} = {tabuada}')
