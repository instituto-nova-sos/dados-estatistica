"""
Exercicio 09 - Geracao de grafico

Objetivo:
Criar um grafico de barras simples.

Tarefa:
1. Leia datasets/vendas.csv.
2. Some a quantidade vendida por produto.
3. Crie um grafico de barras com matplotlib.
"""
import csv
import matplotlib.pyplot as plot

vendas_produto = {}
with open(file='datasets/vendas.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        if linha['product'] not in vendas_produto:
            vendas_produto[linha['product']] = 0
        vendas_produto[linha['product']] += int(linha['quantity'])

print(vendas_produto)

plot.title('Vendas x Produtos')
plot.bar(vendas_produto.keys(), vendas_produto.values())
plot.show()
