"""
Exercicio 03 - Moda

Objetivo:
Descobrir qual valor aparece mais vezes.

Tarefa:
1. Conte quantas vezes cada produto aparece na lista.
2. Descubra o produto mais frequente.
3. Imprima o nome do produto e sua frequencia.
"""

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

# Escreva sua solucao abaixo.
contador = {}
for produto in produtos_vendidos:
    if produto not in contador:
        contador[produto] = 0
    contador[produto] += 1


print("Contagem de produtos vendidos:", contador)
produto_mais_frequente = max(contador, key=contador.get)
print("Produto mais frequente:", produto_mais_frequente)
print("Frequencia:", contador[produto_mais_frequente])






