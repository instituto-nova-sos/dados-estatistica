"""
Aula 04 - Outliers

Explicacao:
Outliers sao valores muito fora do padrao. Eles podem ser reais ou erros.

Exemplos:
- Salario de uma pessoa executiva em uma lista de salarios baixos.
- Dia extraordinario de vendas por causa de uma promocao.
- Erro de digitacao, como escrever 900 no lugar de 90.

Outliers importam porque podem alterar medias, graficos e conclusoes.

Saida esperada:
O programa mostra como a media muda mais do que a mediana quando ha outlier.

Desafio:
Remova ou altere o outlier da lista de vendas e compare as conclusoes.
"""

import statistics


def analisar(nome, valores):
    print(nome)
    print("Valores:", valores)
    print("Media:", round(statistics.mean(valores), 2))
    print("Mediana:", statistics.median(valores))
    print()


print("AULA 04 - OUTLIERS")
print("-" * 30)

salarios_sem_outlier = [1400, 1500, 1600, 1700, 1800, 1900]
salarios_com_outlier = [1400, 1500, 1600, 1700, 1800, 1900, 30000]

analisar("Salarios sem outlier", salarios_sem_outlier)
analisar("Salarios com salario executivo", salarios_com_outlier)

vendas_normais = [80, 95, 100, 105, 90, 110, 98]
vendas_com_promocao = [80, 95, 100, 105, 90, 110, 500]

analisar("Vendas normais", vendas_normais)
analisar("Vendas com dia extraordinario", vendas_com_promocao)

possiveis_erros = [42, 39, 41, 40, 400]
analisar("Possivel erro de digitacao", possiveis_erros)

print("Conclusao:")
print("A mediana costuma ser mais resistente a valores extremos.")
print("Nem todo outlier deve ser removido. Primeiro entenda o contexto.")
