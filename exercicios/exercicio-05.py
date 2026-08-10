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
VERDE = "\033[32m"
LARANJA = "\033[33m" 
AZUL = "\033[34m"
RESET = "\033[0m"
salarios_organizados = sorted(salarios)

menor_salario = salarios_organizados[0]
maior_salario = salarios_organizados[-1]
amplitude = maior_salario - menor_salario

salarios_organizados[0] = f'{salarios_organizados[0]}(m)'
salarios_organizados[-1] = f'{salarios_organizados[-1]}(M)'

print(salarios_organizados)

print(f'{VERDE}O menor valor é: {menor_salario}')
print(f'{LARANJA}O maior valor é: {maior_salario}')
print(f'{AZUL}A amplitude nessa situação é: {amplitude}')
print(f'{RESET}')






