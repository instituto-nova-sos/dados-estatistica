"""
Aula 03 - Distribuicao e variabilidade

Explicacao:
Distribuicao e a forma como os valores aparecem em um conjunto de dados.
Variabilidade mostra o quanto os dados mudam de um valor para outro.

Duas turmas podem ter a mesma media, mas comportamentos completamente
diferentes. Por isso, olhar apenas a media pode esconder detalhes importantes.

Variancia mede espalhamento, mas pode ser dificil de interpretar no inicio.
Desvio padrao e mais intuitivo: ele indica, aproximadamente, o quanto os valores
costumam se afastar da media.

Saida esperada:
O programa compara media, variancia, desvio padrao e coeficiente de variacao.
Tambem compara distribuicoes simetricas e assimetricas com histogramas.

Desafio:
Crie conjuntos com assimetria a direita e a esquerda e compare media e mediana.
"""

import statistics

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


def mostrar_resumo(nome, valores):
    media = statistics.mean(valores)
    variancia = statistics.variance(valores)
    desvio = statistics.stdev(valores)
    coeficiente_variacao = (desvio / media) * 100 if media != 0 else None

    print(nome)
    print("Valores:", valores)
    print("Media:", round(media, 2))
    print("Variancia amostral:", round(variancia, 2))
    print("Desvio padrao:", round(desvio, 2))
    if coeficiente_variacao is None:
        print("Coeficiente de variacao: nao definido para media zero.")
    else:
        print("Coeficiente de variacao:", round(coeficiente_variacao, 2), "%")
    print()


print("AULA 03 - DISTRIBUICAO E VARIABILIDADE")
print("-" * 45)

turma_a = [7, 7, 8, 8, 8, 9, 9]
turma_b = [2, 5, 7, 8, 9, 12, 13]

mostrar_resumo("Turma A", turma_a)
mostrar_resumo("Turma B", turma_b)

vendas_estaveis = [50, 52, 49, 51, 50, 53, 49]
vendas_instaveis = [20, 80, 15, 90, 45, 70, 30]

mostrar_resumo("Vendas estaveis", vendas_estaveis)
mostrar_resumo("Vendas instaveis", vendas_instaveis)

simetrica = [2, 3, 4, 5, 6, 7, 8]
assimetrica_direita = [2, 3, 3, 4, 4, 5, 20]
assimetrica_esquerda = [-10, 5, 6, 6, 7, 7, 8]

distribuicoes = [
    ("Simetrica", simetrica),
    ("Assimetrica a direita", assimetrica_direita),
    ("Assimetrica a esquerda", assimetrica_esquerda),
]

print("Forma das distribuicoes:")
for nome, valores in distribuicoes:
    print(
        nome,
        "| media:",
        round(statistics.mean(valores), 2),
        "| mediana:",
        statistics.median(valores),
    )

if plt is None:
    print("\nMatplotlib nao esta instalado; os histogramas nao serao exibidos.")
else:
    figura, eixos = plt.subplots(1, 3, figsize=(12, 3))

    for eixo, (titulo, valores) in zip(eixos, distribuicoes):
        eixo.hist(valores, bins=7, edgecolor="black")
        eixo.axvline(
            statistics.mean(valores),
            color="red",
            linestyle="--",
            label="Media",
        )
        eixo.axvline(
            statistics.median(valores),
            color="green",
            linestyle=":",
            label="Mediana",
        )
        eixo.set_title(titulo)
        eixo.set_xlabel("Valor")
        eixo.set_ylabel("Frequencia")
        eixo.legend()

    figura.suptitle("Forma, media e mediana")
    figura.tight_layout()
    plt.show()

print("Pensamento critico:")
print("A media resume, mas nao mostra toda a historia.")
print("Antes de concluir, observe tambem a variabilidade.")
print("A variancia fica na unidade ao quadrado; o desvio volta a unidade original.")
print("A direcao da cauda costuma deslocar a media mais do que a mediana.")
