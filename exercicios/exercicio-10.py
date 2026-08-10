"""
Exercicio 10 - Relatorio de analise de dados

Objetivo:
Produzir uma pequena analise textual.

Tarefa:
1. Leia datasets/temperatura_vendas.csv.
2. Calcule a media de temperatura.
3. Calcule a media de vendas de sorvete.
4. Crie um grafico de dispersao.
5. Escreva conclusoes no terminal.

Inclua no texto:
- Uma observacao sobre correlacao.
- Um alerta de que correlacao nao e causalidade.
"""
import csv
import statistics
import matplotlib.pyplot as plt

temperaturas = []
vendas = []
with open(file='datasets/temperatura_vendas.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        temperaturas.append(int(linha['temperature']))
        vendas.append(int(linha['ice_cream_sales']))

media_temperatura = statistics.mean(temperaturas)
media_vendas = statistics.mean(vendas)

print("Media temperatura:", media_temperatura)
print("Media vendas:", media_vendas)

plt.title("Grafico Dispersão de Vendas por Temperatura", color="blue")
plt.scatter(temperaturas, vendas, color="red")
plt.xlabel("Temperatura", color="pink")
plt.xticks(range(min(temperaturas), max(temperaturas) + 1, 1))
plt.ylabel("Vendas", color="orange")
plt.grid(True,           # Ativa o grid
         color='0',    # Define a cor (0.9 é quase branco, 0 é preto)
         linestyle='--', # Estilo da linha (tracejado)
         linewidth=0.5)  # Espessura da linha (mais fina para ficar discreto)
plt.show()

print("De acordo com o grafico de dispersao. Os dados indicam uma correlacao positiva entre temperatura e vendas.")
print("Correlacao nao implica causalidade.")






