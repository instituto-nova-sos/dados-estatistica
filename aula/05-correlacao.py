"""
Aula 05 - Correlacao

Explicacao:
Correlacao e uma relacao entre duas variaveis.

- Correlacao positiva: quando uma sobe, a outra tende a subir.
- Correlacao negativa: quando uma sobe, a outra tende a cair.
- Sem correlacao clara: nao aparece um padrao evidente.

Importante:
Correlacao nao e causalidade. Duas coisas podem crescer juntas sem que uma seja
a causa direta da outra.

Saida esperada:
O programa mostra tres graficos de dispersao.

Desafio:
Crie um novo exemplo de correlacao usando dados do seu cotidiano.
"""

try:
    import matplotlib.pyplot as plt
except ModuleNotFoundError:
    plt = None


print("AULA 05 - CORRELACAO")
print("-" * 30)

horas_estudo = [1, 2, 3, 4, 5, 6, 7]
notas = [4, 5, 6, 7, 8, 8.5, 9]

temperatura = [18, 20, 22, 24, 26, 28, 30]
vendas_chocolate_quente = [80, 72, 65, 55, 45, 35, 25]

publicidade = [100, 200, 300, 400, 500, 600, 700]
vendas = [40, 42, 39, 45, 43, 44, 41]

if plt is None:
    print("Matplotlib nao esta instalado neste ambiente.")
    print("Instale matplotlib para visualizar os graficos desta aula.")
else:
    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.scatter(horas_estudo, notas)
    plt.title("Positiva")
    plt.xlabel("Horas de estudo")
    plt.ylabel("Notas")

    plt.subplot(1, 3, 2)
    plt.scatter(temperatura, vendas_chocolate_quente)
    plt.title("Negativa")
    plt.xlabel("Temperatura")
    plt.ylabel("Vendas de chocolate quente")

    plt.subplot(1, 3, 3)
    plt.scatter(publicidade, vendas)
    plt.title("Sem padrao claro")
    plt.xlabel("Investimento em publicidade")
    plt.ylabel("Vendas")

    plt.tight_layout()
    plt.show()

print("Interpretacao:")
print("Horas de estudo e notas parecem ter correlacao positiva.")
print("Temperatura e chocolate quente parecem ter correlacao negativa.")
print("Publicidade e vendas nao mostram padrao claro neste exemplo.")
print("Lembrete: correlacao nao prova causa.")
