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
- Frequencias absoluta, relativa e acumulada
- Minimo
- Maximo
- Amplitude
- Quartis
- Resumo de cinco numeros

Saida esperada:
O programa imprime medidas de centro, frequencias, quartis e amplitude. Tambem
mostra por que o tamanho valido pode ser menor que o numero de registros.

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

maior_frequencia = max(frequencias.values())
if maior_frequencia == 1:
    modas = []
else:
    modas = [
        nota
        for nota, frequencia in frequencias.items()
        if frequencia == maior_frequencia
    ]

menor = min(notas)
maior = max(notas)
amplitude = maior - menor
q1, q2, q3 = statistics.quantiles(
    notas,
    n=4,
    method="inclusive",
)

print("\nCalculos manuais:")
print("Contagem:", contagem)
print("Soma:", soma)
print("Media:", round(media, 2))
print("Mediana:", mediana)
print("Frequencias:", frequencias)
print("Moda(s):", modas if modas else "Nao ha moda")
print("Minimo:", menor)
print("Maximo:", maior)
print("Amplitude:", amplitude)

print("\nTabela de frequencias:")
frequencia_acumulada = 0
for nota in sorted(frequencias):
    frequencia_absoluta = frequencias[nota]
    frequencia_relativa = frequencia_absoluta / contagem * 100
    frequencia_acumulada += frequencia_absoluta
    print(
        "Nota:",
        nota,
        "| absoluta:",
        frequencia_absoluta,
        "| relativa:",
        round(frequencia_relativa, 2),
        "%",
        "| acumulada:",
        frequencia_acumulada,
    )

print("\nUsando a biblioteca statistics:")
print("Media:", round(statistics.mean(notas), 2))
print("Mediana:", statistics.median(notas))
print("Moda(s):", statistics.multimode(notas))
print("Q1:", q1)
print("Q2 (mediana):", q2)
print("Q3:", q3)
print("Resumo de cinco numeros:", [menor, q1, q2, q3, maior])

print("\nVantagens:")
print("As funcoes prontas reduzem erro e deixam o codigo menor.")

print("\nLimitacoes:")
print("Multimode pode devolver todos os valores quando nenhum se repete.")
print("A media pode ser afetada por valores muito altos ou muito baixos.")

notas_com_ausentes = [8.0, None, 7.5, 9.0, None]
notas_validas = []
for nota in notas_com_ausentes:
    if nota is not None:
        notas_validas.append(nota)

print("\nDados ausentes:")
print("Registros:", len(notas_com_ausentes))
print("Notas validas:", len(notas_validas))
print(
    "Media valida:",
    round(statistics.mean(notas_validas), 2),
    "calculada com",
    len(notas_validas),
    "de",
    len(notas_com_ausentes),
    "observacoes.",
)
print("Ausente nao e zero e nao deve ser substituido automaticamente.")
