"""
Exercicio 06 - Desvio padrao

Objetivo:
Entender a variabilidade de um conjunto de dados.

Tarefa:
1. Importe statistics.
2. Calcule a media e o desvio padrao das notas.
3. Imprima uma interpretacao simples.
"""
import statistics
notas = [6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0]

# Escreva sua solucao abaixo.
media = statistics.mean(notas)
desvio_padrao = statistics.stdev(notas)

print(f"Média: {media}")
print(f"Desvio Padrão: {desvio_padrao}")


#   Dúvidas:
#   1) Por que usaram o import statistics nesse exercicio?
#   2) O que é statiscs.mean?
#   3) O que é .stdev???????
#
#
#   1) Import statistcs é pegar uma área do python quye não fica aberta normalmente pois deixaria pesado devido a variedade de funções extras
#   2) É uma dessas funções extras o .mean é de média
#   3) Da mesma forma stdev é uma função extra pra calcular o desvio padrão!
#   
#    Super simples!!!!








