W """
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
O programa compara conjuntos com medias iguais e desvios padrao diferentes.

Desafio:
Crie dois conjuntos de salarios com a mesma media e compare os desvios padrao.
"""

import statistics


def mostrar_resumo(nome, valores):
    media = statistics.mean(valores)
    desvio = statistics.stdev(valores)

    print(nome)
    print("Valores:", valores)
    print("Media:", round(media, 2))
    print("Desvio padrao:", round(desvio, 2))

    if desvio < 1:
        print("Interpretacao: valores bem proximos da media.")
    elif desvio < 3:
        print("Interpretacao: existe uma variacao moderada.")
    else:
        print("Interpretacao: valores bem espalhados.")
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

print("Pensamento critico:")
print("A media resume, mas nao mostra toda a historia.")
print("Antes de concluir, observe tambem a variabilidade.")
