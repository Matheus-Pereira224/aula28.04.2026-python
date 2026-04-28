#Coleções
#São variaveis de memoria que tem multiplos valores
#Cada valor é chamado de item (ou elemento) que podem ser do mesmo tipo de dado
#ou de tipos diferentes: homogeneas ou heterogeneas rspectivamente

#Toda coleção é um elemneto INTERAVEL
#significa que pode ir de um em um, que é percorrivel

#Há vários tipos de coleções: LISTAS, CONJUNTOS(set), TUPLAS, DICIONERIOS(formulario, chave/valor)

#LISTA
#Caracteristicas
#poderosa, flexivel, performatica, conjunto de comandos para manipulação completas
#Mutavel: depois de criada, a lista permite acresentar, retirar, modificar elementos
#Expansivel: pode aumentar seu conjunto de dados a partir de outra lista
#Aceita tipos diferentes de dados
#Indexada: cada elemneto possui uma posição dentro da lista
#Permite duplicados
#Ordenaveis --> A ordenação natural só acontece se todos os elementos forem do mesmo tipo
#simbolo: []

titulo= 'Lista'
print(f'{titulo:^30}')
minhaLista=['café', 'água', 'açucar']
print(minhaLista)

#E se eu quisesse imprimir somente o café?
#Entender como acessar cada elemeno pelo índice
#Toda coleção indexada começa no ZERO
minhaLista=['café', 'água', 'açucar', 'canela', 'café']
print(minhaLista)

#0         1        2         3        4
#-5       -4       -3        -2       -1
#'café', 'água', 'açucar', 'canela', 'café'
print(f'primeiro elemneto: {minhaLista[0]}')
print(f'segundo elemneto: {minhaLista[1]}')
print(f'tamanho da Lista:{len(minhaLista)}')
print(f'último elemento: {minhaLista[4]}')
print(f'último elemento: {minhaLista[len(minhaLista)-1]}')

print(f'último elemento: {minhaLista[-1]}')
print(f'primeiro elemneto: {minhaLista[-5]}')

#tentando acessar um indice que não existe
#print(f'ultimo elemento:{minhaLista[5]}')

#como acrescentar itens em uma lista?
#O metodo append faz isso
print('\n')
print(minhaLista)
minhaLista.append('chantilly')
minhaLista.append('especiarias')
print(minhaLista)

#Para remover itens da lista?
#Usamos o metodo pop
#ele sem parametro remove DO FIM DA LISTA
minhaLista.pop()
print(minhaLista)
#Mas eu posso remover um item especifico com o pop
#Basta passar o indice
#removendo o açucar
minhaLista.pop(2)
print(minhaLista)
print('\n')

#Tod o Elemento  iteravel podemos percorrer através do FOR
for item in minhaLista:
    print(item)
print('\n')

#percorrendo a Lista pelos INDICES da Lista
for i in range(len(minhaLista)):
    print(minhaLista[i])