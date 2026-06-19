"""
Aula 02 - Estatistica descritiva

Explicacao:
Estatistica descritiva resume um conjunto de dados. Ela ajuda a responder:
quantos valores existem, qual e o valor medio, qual valor aparece mais e qual e
a distancia entre o menor e o maior valor.

Conceitos:
- Contagem
- Soma
- Media
- Mediana
- Moda
- Minimo
- Maximo
- Amplitude

Saida esperada:
O programa imprime os calculos feitos manualmente e depois usando statistics.

Desafio:
Troque a lista de notas por notas da sua turma ficticia e observe o que muda.
"""

import statistics


notas = [8.5, 7.0, 9.0, 6.5, 8.0, 7.5, 9.5, 5.0, 8.0]

print("AULA 02 - ESTATISTICA DESCRITIVA")
print("-" * 40)
print("Notas:", notas)

# Implementacao manual.
contagem = len(notas)
soma = sum(notas)
media = soma / contagem

notas_ordenadas = sorted(notas)
meio = contagem // 2

if contagem % 2 == 1:
    mediana = notas_ordenadas[meio]
else:
    mediana = (notas_ordenadas[meio - 1] + notas_ordenadas[meio]) / 2

frequencias = {}
for nota in notas:
    if nota not in frequencias:
        frequencias[nota] = 0
    frequencias[nota] += 1

moda = None
maior_frequencia = 0
for nota, frequencia in frequencias.items():
    if frequencia > maior_frequencia:
        moda = nota
        maior_frequencia = frequencia

menor = min(notas)
maior = max(notas)
amplitude = maior - menor

print("\nCalculos manuais:")
print("Contagem:", contagem)
print("Soma:", soma)
print("Media:", round(media, 2))
print("Mediana:", mediana)
print("Moda:", moda)
print("Minimo:", menor)
print("Maximo:", maior)
print("Amplitude:", amplitude)

print("\nUsando a biblioteca statistics:")
print("Media:", round(statistics.mean(notas), 2))
print("Mediana:", statistics.median(notas))
print("Moda:", statistics.mode(notas))

print("\nVantagens:")
print("As funcoes prontas reduzem erro e deixam o codigo menor.")

print("\nLimitacoes:")
print("A funcao mode pode nao representar bem dados com varias modas.")
print("A media pode ser afetada por valores muito altos ou muito baixos.")
