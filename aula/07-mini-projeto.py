"""
Aula 07 - Mini-projeto

Projeto: Analise de Dados de uma Pequena Loja

Explicacao:
Este arquivo simula uma tarefa de analise de dados de nivel junior.
Vamos ler arquivos CSV, calcular estatisticas, gerar graficos, detectar possiveis
outliers, comparar produtos e produzir conclusoes textuais.

Saida esperada:
O programa imprime um relatorio no terminal e abre graficos de apoio.

Desafio:
Inclua uma nova coluna no CSV, como forma de pagamento, e analise qual forma foi
mais comum.
"""

import csv
import statistics

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


CAMINHO_VENDAS = "datasets/vendas.csv"
CAMINHO_TEMPERATURA = "datasets/temperatura_vendas.csv"


def ler_vendas(caminho):
    vendas = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            quantidade = int(linha["quantity"])
            preco = float(linha["unit_price"])
            vendas.append(
                {
                    "data": linha["date"],
                    "produto": linha["product"],
                    "quantidade": quantidade,
                    "preco": preco,
                    "total": quantidade * preco,
                }
            )
    return vendas


def ler_temperatura(caminho):
    dados = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            dados.append(
                {
                    "dia": int(linha["day"]),
                    "temperatura": int(linha["temperature"]),
                    "vendas_sorvete": int(linha["ice_cream_sales"]),
                }
            )
    return dados


def agrupar_total_por_produto(vendas):
    totais = {}
    for venda in vendas:
        produto = venda["produto"]
        if produto not in totais:
            totais[produto] = 0
        totais[produto] += venda["total"]
    return totais


def agrupar_quantidade_por_produto(vendas):
    quantidades = {}
    for venda in vendas:
        produto = venda["produto"]
        if produto not in quantidades:
            quantidades[produto] = 0
        quantidades[produto] += venda["quantidade"]
    return quantidades


def detectar_outliers(valores):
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


def imprimir_relatorio(vendas):
    totais = [venda["total"] for venda in vendas]
    total_geral = sum(totais)
    ticket_medio = statistics.mean(totais)
    ticket_mediano = statistics.median(totais)
    maior_venda = max(totais)
    menor_venda = min(totais)
    outliers, limite_inferior, limite_superior = detectar_outliers(totais)
    total_por_produto = agrupar_total_por_produto(vendas)
    quantidade_por_produto = agrupar_quantidade_por_produto(vendas)

    produto_maior_faturamento = max(total_por_produto, key=total_por_produto.get)
    produto_maior_quantidade = max(
        quantidade_por_produto,
        key=quantidade_por_produto.get,
    )

    print("MINI-PROJETO - ANALISE DE UMA PEQUENA LOJA")
    print("-" * 50)
    print("Quantidade de registros:", len(vendas))
    print("Faturamento total: R$", round(total_geral, 2))
    print("Ticket medio por registro: R$", round(ticket_medio, 2))
    print("Ticket mediano por registro: R$", round(ticket_mediano, 2))
    print("Menor venda: R$", round(menor_venda, 2))
    print("Maior venda: R$", round(maior_venda, 2))
    print(
        "Limites do IQR para possiveis outliers: R$",
        round(limite_inferior, 2),
        "a R$",
        round(limite_superior, 2),
    )
    print("Possiveis outliers:", [round(valor, 2) for valor in outliers])

    print("\nFaturamento por produto:")
    for produto, total in total_por_produto.items():
        print(produto, "- R$", round(total, 2))

    print("\nConclusoes textuais:")
    print("Produto com maior faturamento:", produto_maior_faturamento)
    print("Produto com maior quantidade vendida:", produto_maior_quantidade)

    if outliers:
        print("Ha vendas muito acima do padrao. Investigue o contexto.")
    else:
        print("Nao foram encontrados outliers pelo criterio usado.")

    print("A analise sugere padroes, mas nao substitui conhecimento do negocio.")


def criar_graficos(vendas, temperatura_vendas):
    if plt is None:
        print("\nMatplotlib nao esta instalado neste ambiente.")
        print("A analise textual foi executada, mas os graficos foram pulados.")
        return

    total_por_produto = agrupar_total_por_produto(vendas)
    quantidade_por_produto = agrupar_quantidade_por_produto(vendas)
    totais = [venda["total"] for venda in vendas]

    produtos = list(total_por_produto.keys())
    faturamentos = list(total_por_produto.values())
    quantidades = list(quantidade_por_produto.values())

    temperaturas = [item["temperatura"] for item in temperatura_vendas]
    vendas_sorvete = [item["vendas_sorvete"] for item in temperatura_vendas]

    plt.figure(figsize=(12, 8))

    plt.subplot(2, 2, 1)
    plt.bar(produtos, faturamentos)
    plt.title("Faturamento por produto")
    plt.xticks(rotation=20)

    plt.subplot(2, 2, 2)
    plt.bar(produtos, quantidades)
    plt.title("Quantidade vendida por produto")
    plt.xticks(rotation=20)

    plt.subplot(2, 2, 3)
    plt.hist(totais, bins=8)
    plt.title("Distribuicao dos valores de venda")
    plt.xlabel("Valor da venda")
    plt.ylabel("Frequencia")

    plt.subplot(2, 2, 4)
    plt.scatter(temperaturas, vendas_sorvete)
    plt.title("Temperatura x vendas de sorvete")
    plt.xlabel("Temperatura")
    plt.ylabel("Vendas de sorvete")

    plt.tight_layout()
    plt.show()


vendas_loja = ler_vendas(CAMINHO_VENDAS)
dados_temperatura = ler_temperatura(CAMINHO_TEMPERATURA)

imprimir_relatorio(vendas_loja)
criar_graficos(vendas_loja, dados_temperatura)

print("\nPensamento critico:")
print("Correlacao entre temperatura e sorvete nao prova causa sozinha.")
print("Amostras pequenas podem nao representar o ano inteiro.")
print("Dados de uma unica loja podem nao representar todas as lojas.")
