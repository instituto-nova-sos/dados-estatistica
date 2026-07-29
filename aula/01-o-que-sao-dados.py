"""
Aula 01 - O que sao dados?

Explicacao:
Dados sao registros brutos. Eles podem ser numeros, textos, datas ou categorias.
Informacao e o sentido que construimos a partir desses dados.

Exemplo:
- Dado: 35
- Informacao: em um dia de 35 graus, a loja vendeu mais sorvetes.

Dados estruturados sao organizados em linhas e colunas, como uma planilha.
As colunas podem representar variaveis categoricas ou numericas.
Empresas coletam dados para entender clientes, melhorar produtos, reduzir custos
e tomar decisoes. A IA tambem depende de dados, porque modelos aprendem a partir
de exemplos.

Saida esperada:
O programa imprime exemplos de dados brutos, informacoes interpretadas e uma
pequena tabela de vendas. Tambem classifica variaveis categoricas e numericas.

Desafio:
Crie uma nova lista com dados de uma situacao do seu bairro, escola ou trabalho.
Depois escreva uma frase explicando qual informacao pode sair desses dados.
"""


print("AULA 01 - O QUE SAO DADOS?")
print("-" * 40)

# Dados soltos: ainda nao contam uma historia completa.
temperatura = 35
vendas_sorvete = 112

print("Dados brutos:")
print("Temperatura:", temperatura)
print("Vendas de sorvete:", vendas_sorvete)

print("\nInformacao interpretada:")
print("Em um dia quente, a venda de sorvetes foi alta.")

# Dados estruturados: parecem uma pequena planilha.
vendas = [
    {"produto": "Caderno", "quantidade": 4, "preco": 18.90},
    {"produto": "Caneta", "quantidade": 12, "preco": 3.50},
    {"produto": "Mochila", "quantidade": 1, "preco": 89.90},
]

print("\nDados estruturados de vendas:")
for venda in vendas:
    total = venda["quantidade"] * venda["preco"]
    print(venda["produto"], "- total vendido: R$", round(total, 2))

variaveis = [
    ("produto", "categorica nominal", "frequencias e moda"),
    ("satisfacao", "categorica ordinal", "frequencias, moda e ordem"),
    ("quantidade", "numerica discreta", "media, mediana e variabilidade"),
    ("preco", "numerica continua", "media, mediana e variabilidade"),
    ("codigo_cliente", "categorica nominal", "frequencias, nao media"),
]

print("\nTipos de variaveis:")
for nome, tipo, resumos in variaveis:
    print(nome, "->", tipo, "->", resumos)

print("\nPor que isso importa para IA?")
print("Modelos de IA aprendem olhando muitos exemplos organizados.")
print("Se os dados estiverem errados, a IA pode aprender conclusoes erradas.")

print("\nPensamento critico:")
print("Dados nao falam sozinhos. Pessoas precisam analisar o contexto.")
