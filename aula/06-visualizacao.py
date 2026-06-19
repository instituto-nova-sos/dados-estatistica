"""
Aula 06 - Visualizacao de dados

Explicacao:
Graficos ajudam a enxergar padroes, comparacoes e mudancas.
Mas graficos tambem podem enganar se forem mal escolhidos ou mal formatados.

Tipos abordados:
- Grafico de barras
- Grafico de linhas
- Grafico de pizza
- Histograma
- Grafico de dispersao

Saida esperada:
O programa abre uma janela com cinco graficos.

Desafio:
Mude os dados e escolha o grafico mais adequado para cada pergunta.
"""

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


print("AULA 06 - VISUALIZACAO")
print("-" * 30)

produtos = ["Caderno", "Caneta", "Mochila", "Lapis"]
quantidades = [42, 120, 18, 150]

dias = [1, 2, 3, 4, 5, 6, 7]
vendas_por_dia = [80, 95, 90, 110, 130, 125, 140]

participacao = [35, 30, 20, 15]

notas = [5, 6, 6, 7, 7, 7, 8, 8, 9, 10]

temperaturas = [22, 24, 26, 28, 30, 32]
vendas_sorvete = [38, 47, 58, 67, 80, 91]

if plt is None:
    print("Matplotlib nao esta instalado neste ambiente.")
    print("Instale matplotlib para visualizar os graficos desta aula.")
else:
    plt.figure(figsize=(12, 8))

    plt.subplot(2, 3, 1)
    plt.bar(produtos, quantidades)
    plt.title("Barras")
    plt.xticks(rotation=20)

    plt.subplot(2, 3, 2)
    plt.plot(dias, vendas_por_dia, marker="o")
    plt.title("Linhas")
    plt.xlabel("Dia")
    plt.ylabel("Vendas")

    plt.subplot(2, 3, 3)
    plt.pie(participacao, labels=produtos, autopct="%1.0f%%")
    plt.title("Pizza")

    plt.subplot(2, 3, 4)
    plt.hist(notas, bins=5)
    plt.title("Histograma")
    plt.xlabel("Notas")
    plt.ylabel("Frequencia")

    plt.subplot(2, 3, 5)
    plt.scatter(temperaturas, vendas_sorvete)
    plt.title("Dispersao")
    plt.xlabel("Temperatura")
    plt.ylabel("Vendas de sorvete")

    plt.tight_layout()
    plt.show()

print("Quando usar:")
print("Barras: comparar categorias.")
print("Linhas: acompanhar mudancas no tempo.")
print("Pizza: mostrar partes de um todo, com poucas categorias.")
print("Histograma: ver distribuicao de valores numericos.")
print("Dispersao: observar relacao entre duas variaveis.")

print("\nQuando nao usar e erros comuns:")
print("Nao use pizza com muitas categorias.")
print("Nao corte o eixo para exagerar diferencas sem avisar.")
print("Nao escolha grafico bonito se ele dificulta a leitura.")
print("Nao conclua causalidade apenas olhando uma correlacao.")
