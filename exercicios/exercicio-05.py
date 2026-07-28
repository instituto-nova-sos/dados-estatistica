"""
Exercicio 05 - Amplitude

Objetivo:
Calcular a diferenca entre o maior e o menor valor.

Tarefa:
1. Use a lista de salarios.
2. Calcule a amplitude.
3. Explique em uma frase o que ela representa.
"""

salarios = [1400, 1600, 1550, 1800, 1750, 2000]

# Escreva sua solucao abaixo.
menor_salario = min(salarios)
maior_salario = max(salarios)
amplitude = maior_salario - menor_salario
print("Menor salario:", menor_salario)
print("Maior salario:", maior_salario)
print("Amplitude dos salarios:", amplitude)
