"""
Exercicio 06 - Desvio padrao

Objetivo:
Entender a variabilidade de um conjunto de dados.

Tarefa:
1. Importe statistics.
2. Trate as notas como uma amostra.
3. Calcule media, variancia, desvio padrao e coeficiente de variacao.
4. Imprima os resultados e uma interpretacao dependente do contexto.
"""

import statistics

notas = [6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0]

# Escreva sua solucao abaixo.
media = statistics.mean(notas)
mediana = statistics.median(notas)
variancia = statistics.variance(notas)  # amostral
desvio_padrao = statistics.stdev(notas)  # amostral
print("Media das notas: ", media)
print("Mediana das notas: ", mediana)
print("Variancia amostral das notas: ", variancia)
print("Desvio padrao das notas: ", desvio_padrao)
coeficiente_variacao = (desvio_padrao / media) * 100
print(f"Coeficiente de variacao de {coeficiente_variacao:.2f}%")

print(
    "O CV descreve a variabilidade relativa, mas sua interpretacao "
    "depende do contexto."
)
