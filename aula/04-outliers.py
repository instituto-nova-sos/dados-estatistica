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


def detectar_por_media_e_desvio(valores):
    media = statistics.mean(valores)
    desvio = statistics.stdev(valores)
    limite_inferior = media - (2 * desvio)
    limite_superior = media + (2 * desvio)
    outliers = [
        valor
        for valor in valores
        if valor < limite_inferior or valor > limite_superior
    ]
    return outliers, limite_inferior, limite_superior


def detectar_por_iqr(valores):
    q1, _, q3 = statistics.quantiles(valores, n=4, method="inclusive")
    iqr = q3 - q1
    limite_inferior = q1 - (1.5 * iqr)
    limite_superior = q3 + (1.5 * iqr)
    outliers = [
        valor
        for valor in valores
        if valor < limite_inferior or valor > limite_superior
    ]
    return outliers, limite_inferior, limite_superior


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

vendas_com_dois_extremos = [1, 80, 90, 95, 100, 105, 110, 500]
outliers_desvio, inferior_desvio, superior_desvio = (
    detectar_por_media_e_desvio(vendas_com_dois_extremos)
)
outliers_iqr, inferior_iqr, superior_iqr = detectar_por_iqr(
    vendas_com_dois_extremos
)

print("Comparacao de criterios:", vendas_com_dois_extremos)
print(
    "Media +/- 2 desvios:",
    [round(inferior_desvio, 2), round(superior_desvio, 2)],
    "->",
    outliers_desvio,
)
print(
    "Limites do IQR:",
    [round(inferior_iqr, 2), round(superior_iqr, 2)],
    "->",
    outliers_iqr,
)
print()

print("Conclusao:")
print("A mediana costuma ser mais resistente a valores extremos.")
print("Nem todo outlier deve ser removido. Primeiro entenda o contexto.")
print("Nenhum criterio prova sozinho que um valor e erro.")
