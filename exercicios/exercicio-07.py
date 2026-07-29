"""
Exercicio 07 - Identificacao de outlier

Objetivo:
Encontrar um valor muito fora do padrao.

Tarefa:
1. Calcule Q1 e Q3 com statistics.quantiles e method="inclusive".
2. Calcule o IQR e os limites inferior e superior.
3. Considere possivel outlier todo valor fora desses limites.
4. Compare o resultado com os limites media +/- 2 * desvio.
5. Imprima os resultados e explique por que eles podem ser diferentes.
"""
import statistics

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None

vendas = [1, 80, 95, 100, 105, 90, 110, 500]

# Escreva sua solucao abaixo.
q1, _, q3 = statistics.quantiles(vendas, n=4, method="inclusive")
iqr = q3 - q1
limite_inferior_iqr = q1 - (1.5 * iqr)
limite_superior_iqr = q3 + (1.5 * iqr)

outliers_iqr = []
for venda in vendas:
    if venda < limite_inferior_iqr or venda > limite_superior_iqr:
        outliers_iqr.append(venda)

media = statistics.mean(vendas)
desvio = statistics.stdev(vendas)
limite_inferior_desvio = media - (2 * desvio)
limite_superior_desvio = media + (2 * desvio)

outliers_desvio = []
for venda in vendas:
    if venda < limite_inferior_desvio or venda > limite_superior_desvio:
        outliers_desvio.append(venda)

print("Possiveis outliers pelo IQR:", outliers_iqr)
print("Possiveis outliers por media +/- 2 desvios:", outliers_desvio)
print("Os extremos alteram a media e o desvio e podem mascarar outros extremos.")

# Extra: boxplot.
if plt is None:
    print("Matplotlib nao esta instalado; o boxplot nao sera exibido.")
else:
    plt.boxplot(vendas)
    plt.ylabel("Valor das vendas")
    plt.title("Distribuicao das vendas")
    plt.show()
