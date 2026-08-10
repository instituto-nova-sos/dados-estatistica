"""
Exercicio 08 - Leitura de CSV

Objetivo:
Ler dados estruturados de um arquivo CSV.

Tarefa:
1. Leia datasets/notas_turma.csv usando csv.DictReader.
2. Guarde as notas em uma lista.
3. Calcule a media da turma.
4. Imprima a quantidade de estudantes e a media.
"""
import csv
import statistics

notas = []
with open(file = 'datasets/notas_turma.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        notas.append(float(linha['grade']))

print(notas)
media = statistics.mean(notas)

# Resultados solicitados
print("Quantidade de estudantes da turma:", len(notas))
print("Media da turma:", media)










