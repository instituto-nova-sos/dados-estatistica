"""
Exercicio 04 - Minimo e maximo

Objetivo:
Encontrar o menor e o maior valor.

Tarefa:
1. Use a lista de temperaturas.
2. Mostre a menor temperatura.
3. Mostre a maior temperatura.
"""

temperaturas = [22, 25, 21, 28, 30, 27, 24]

# Escreva sua solucao abaixo.

temperatura_ordem_crescente = sorted(temperaturas)


menor_valor = temperatura_ordem_crescente[0]
maior_valor = temperatura_ordem_crescente[-1]


temperatura_ordem_crescente[0] = f'{temperatura_ordem_crescente[0]}(m)'
temperatura_ordem_crescente[-1] = f'{temperatura_ordem_crescente[-1]}(M)'


print(temperatura_ordem_crescente)
print(f'Menor valor = {menor_valor}')
print(f'Maior valor = {maior_valor}')


#   RELATÓRIO:
#   Um exercício relativamente fácil, mas algo que aprendi de novo ou reforcei foi alterar a estrutura da lista, destacando o 
#   menor e o maior valor dentro dela.
#
#   Para fazer isso, primeiro eu crio uma cópia da lista original utilizando a função sorted(lista) (LINHA 17).
#   Depois disso, criei a variável do menor valor com um [0] (que indica a posição 0) e a do maior valor com um [-1] (LINHA 20-21).
#
#   No exercício, eu troquei o valor do menor e do maior da lista por ele mesmo, com a diferença de que adicionei um "(m)" e "(M)" como 
#   indicativo.
#
#   Observação:
#   Quando eu criei a função do menor e maior valor (LINHA 20-21), criei a variável propositalmente antes de alterá-la com aqueles indicativos.
#   Se eu fizesse isso depois, os indicativos apareceriam na resposta, o que não queremos, pois alteraria o formato do dado, deixando de
#   ser um inteiro e virando uma string.









