"""
Exercicio 02 - Mediana

Objetivo:
Encontrar o valor central de uma lista.

Tarefa:
1. Ordene a lista de idades.
2. Calcule a mediana manualmente.
3. Imprima o resultado.

Lembrete:
Se a quantidade de valores for par, a mediana e a media dos dois valores do meio.
"""

idades = [18, 21, 19, 30, 25, 22, 20, 24]

# Escreva sua solucao abaixo.
lista_organizada = sorted(idades)
itens = len(lista_organizada)

if itens % 2 != 0:
    meio = lista_organizada[itens // 2]
    print(f'{meio}')

if itens % 2 == 0:
    meio_dir = itens // 2
    meio_esq = meio_dir - 1
    mediana = (lista_organizada[meio_esq] + lista_organizada[meio_dir]) / 2
    print(f'{meio}')





