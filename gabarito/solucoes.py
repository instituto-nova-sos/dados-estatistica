"""
Gabarito - Modulo 4: Dados e Estatistica Basica

Este arquivo contem solucoes completas para os 10 exercicios.
Leia apenas depois de tentar resolver sozinho.
"""

import csv
import statistics

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


def solucao_01():
    print("\nEXERCICIO 01 - MEDIA")
    gastos = [25.50, 30.00, 18.75, 42.00, 36.10, 37.65]
    media = sum(gastos) / len(gastos)
    print("Media dos gastos:", round(media, 2))


def solucao_02():
    print("\nEXERCICIO 02 - MEDIANA")
    idades = [18, 21, 19, 30, 25, 22, 20, 24]
    idades_ordenadas = sorted(idades)
    quantidade = len(idades_ordenadas)
    meio = quantidade // 2

    if quantidade % 2 == 1:
        mediana = idades_ordenadas[meio]
    else:
        mediana = (
            idades_ordenadas[meio - 1] + idades_ordenadas[meio]
        ) / 2

    print("Idades ordenadas:", idades_ordenadas)
    print("Mediana:", mediana)


def solucao_03():
    print("\nEXERCICIO 03 - MODA")
    produtos_vendidos = [
        "Caneta",
        "Caderno",
        "Caneta",
        "Lapis",
        "Mochila",
        "Caneta",
        "Lapis",
        "Caderno",
    ]

    frequencias = {}
    for produto in produtos_vendidos:
        if produto not in frequencias:
            frequencias[produto] = 0
        frequencias[produto] += 1

    produto_mais_frequente = None
    maior_frequencia = 0

    for produto, frequencia in frequencias.items():
        if frequencia > maior_frequencia:
            produto_mais_frequente = produto
            maior_frequencia = frequencia

    print("Frequencias:", frequencias)
    print("Moda:", produto_mais_frequente)
    print("Frequencia:", maior_frequencia)


def solucao_04():
    print("\nEXERCICIO 04 - MINIMO E MAXIMO")
    temperaturas = [22, 25, 21, 28, 30, 27, 24]
    print("Menor temperatura:", min(temperaturas))
    print("Maior temperatura:", max(temperaturas))


def solucao_05():
    print("\nEXERCICIO 05 - AMPLITUDE")
    salarios = [1400, 1600, 1550, 1800, 1750, 2000]
    amplitude = max(salarios) - min(salarios)
    print("Amplitude:", amplitude)
    print("Ela representa a distancia entre o maior e o menor salario.")


def solucao_06():
    print("\nEXERCICIO 06 - DESVIO PADRAO")
    notas = [6.0, 6.5, 7.0, 7.5, 8.0, 8.5, 9.0]
    media = statistics.mean(notas)
    variancia = statistics.variance(notas)
    desvio = statistics.stdev(notas)
    coeficiente_variacao = (desvio / media) * 100
    print("Media:", round(media, 2))
    print("Variancia amostral:", round(variancia, 2))
    print("Desvio padrao:", round(desvio, 2))
    print("Coeficiente de variacao:", round(coeficiente_variacao, 2), "%")
    print("A interpretacao da variabilidade depende do contexto.")


def solucao_07():
    print("\nEXERCICIO 07 - OUTLIER")
    vendas = [1, 80, 95, 100, 105, 90, 110, 500]

    q1, _, q3 = statistics.quantiles(vendas, n=4, method="inclusive")
    iqr = q3 - q1
    limite_inferior_iqr = q1 - (1.5 * iqr)
    limite_superior_iqr = q3 + (1.5 * iqr)
    outliers_iqr = [
        venda
        for venda in vendas
        if venda < limite_inferior_iqr or venda > limite_superior_iqr
    ]

    media = statistics.mean(vendas)
    desvio = statistics.stdev(vendas)
    limite_inferior_desvio = media - (2 * desvio)
    limite_superior_desvio = media + (2 * desvio)
    outliers_desvio = [
        venda
        for venda in vendas
        if venda < limite_inferior_desvio or venda > limite_superior_desvio
    ]

    print("Possiveis outliers pelo IQR:", outliers_iqr)
    print("Possiveis outliers por media +/- 2 desvios:", outliers_desvio)
    print("O IQR e menos afetado pelos proprios valores extremos.")


def solucao_08():
    print("\nEXERCICIO 08 - LEITURA DE CSV")
    notas = []

    with open("datasets/notas_turma.csv", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            notas.append(float(linha["grade"]))

    print("Quantidade de estudantes:", len(notas))
    print("Media da turma:", round(statistics.mean(notas), 2))


def solucao_09():
    print("\nEXERCICIO 09 - GRAFICO DE BARRAS")
    if plt is None:
        print("Matplotlib nao esta instalado neste ambiente.")
        print("Instale matplotlib para executar a parte do grafico.")
        return

    quantidades_por_produto = {}

    with open("datasets/vendas.csv", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            produto = linha["product"]
            quantidade = int(linha["quantity"])

            if produto not in quantidades_por_produto:
                quantidades_por_produto[produto] = 0
            quantidades_por_produto[produto] += quantidade

    produtos = list(quantidades_por_produto.keys())
    quantidades = list(quantidades_por_produto.values())

    print("Quantidades por produto:", quantidades_por_produto)

    plt.bar(produtos, quantidades)
    plt.title("Quantidade vendida por produto")
    plt.xlabel("Produto")
    plt.ylabel("Quantidade")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.show()


def solucao_10():
    print("\nEXERCICIO 10 - RELATORIO")
    if plt is None:
        print("Matplotlib nao esta instalado neste ambiente.")
        print("A leitura e o relatorio podem ser feitos sem abrir o grafico.")

    temperaturas = []
    vendas_sorvete = []

    with open(
        "datasets/temperatura_vendas.csv",
        newline="",
        encoding="utf-8",
    ) as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            temperaturas.append(int(linha["temperature"]))
            vendas_sorvete.append(int(linha["ice_cream_sales"]))

    media_temperatura = statistics.mean(temperaturas)
    media_vendas = statistics.mean(vendas_sorvete)

    print("Media de temperatura:", round(media_temperatura, 2))
    print("Media de vendas de sorvete:", round(media_vendas, 2))
    print("Conclusao:")
    print("Os pontos indicam uma correlacao positiva.")
    print("Quando a temperatura aumenta, as vendas tendem a aumentar.")
    print("Mas correlacao nao e causalidade.")
    print("Seria importante analisar outros fatores, como feriados e promocoes.")

    if plt is not None:
        plt.scatter(temperaturas, vendas_sorvete)
        plt.title("Temperatura x vendas de sorvete")
        plt.xlabel("Temperatura")
        plt.ylabel("Vendas de sorvete")
        plt.tight_layout()
        plt.show()


solucao_01()
solucao_02()
solucao_03()
solucao_04()
solucao_05()
solucao_06()
solucao_07()
solucao_08()

print("\nAs solucoes 09 e 10 abrem graficos com matplotlib.")
print("Descomente as linhas abaixo se quiser executar os graficos.")

# solucao_09()
# solucao_10()
