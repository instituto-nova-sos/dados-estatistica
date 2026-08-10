"""
Exercicio 07 - Identificacao de outlier

Objetivo:
Encontrar um valor muito fora do padrao.

Tarefa:
1. Calcule a media da lista de vendas.
2. Calcule o desvio padrao.
3. Considere possivel outlier todo valor acima de media + (2 * desvio).
4. Imprima os possiveis outliers.
"""

# Sua lista com múltiplos outliers

import statistics
vendas = [20, 10, 30, 40, 32, 34, 23, 14, 12]

# Escreva sua solucao abaixo.



media = statistics.mean(vendas)
desvio_padrao = statistics.stdev(vendas)


limite = media + (2 * desvio_padrao)
print(f'Limite calculado: {limite:.2f}\n')


if any(venda > limite for venda in vendas):
    print('Possíveis Outliers encontrados: ')
    for venda in vendas:
        if venda > limite:
            print(venda)


if not any(venda > limite for venda in vendas):
    print('Nenhum outlier encontrado!')





#   O QUE FOI APRENDIDO?
#   
#   Nesse exercicico eu dei uma relembrada de loop e aprendi como usar loops dentro de listas!
#   
#   No geral o exercicio não foi tão dificil a unica parte que eu fiquei errando bastante foi na 
#   parte de loop mesmo porque eu estava insisindo no erro! Eu estava fazendo assim:
#   
#  if any(vendas) < limite então não tem outlier
#   Está errado pelo simples modo que o comando any() sozinho não tem o poder de olhar item por item
#   pra saber se existe outtlier ou não! por isso eu coloquei o loop "venda > limite for venda in vendas" 
#   para ele olhar item por item e saber se existe outlier ou não
#   
#   
#   No inicio do exercicio tive um problema pra saber quando um outlier é considerado um outlier algo que
#   estava na minha cara desde o inicio rsr que é o media + (2 * desvio) | LINHA  10







