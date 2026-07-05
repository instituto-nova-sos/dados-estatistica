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
idades_ordenadas = sorted(idades)
print("Idades ordenadas:", idades_ordenadas)
quantidade = len(idades_ordenadas)
if quantidade % 2 == 1:
    mediana = idades_ordenadas[quantidade // 2]
else:
    meio1 = idades_ordenadas[quantidade // 2 - 1]
    print("Meio 1:", meio1)
    meio2 = idades_ordenadas[quantidade // 2]
    print("Meio 2:", meio2)
    mediana = (meio1 + meio2) / 2
print("Mediana das idades:", mediana)
