# Dados e Estatistica Basica com Python

> **SOS Capacita - Programacao com IA**  
> **Modulo 4 - Dados e Estatistica Basica**

> _"Antes de treinar uma IA, precisamos entender os dados."_

Bem-vindo(a) ao quarto modulo do curso.

Nos modulos anteriores, voce aprendeu logica de programacao, fundamentos de Python, listas, dicionarios e manipulacao basica de dados. Agora vamos dar um passo importante: usar Python para **ler dados reais**, **calcular estatisticas**, **criar graficos** e **interpretar resultados**.

Este README foi escrito para servir como os **slides da aula**. Ele pode ser lido em sequencia durante a explicacao, usado como material de consulta e tambem como guia para executar os exemplos do repositorio.

---

## Sumario

1. [Introducao](#1-introducao)
2. [Primeiro contato com dependencias em Python](#2-primeiro-contato-com-dependencias-em-python)
3. [O que sao dados](#3-o-que-sao-dados)
4. [Estatistica descritiva](#4-estatistica-descritiva)
5. [Distribuicao e variabilidade](#5-distribuicao-e-variabilidade)
6. [Outliers](#6-outliers)
7. [Correlacao](#7-correlacao)
8. [Visualizacao de dados](#8-visualizacao-de-dados)
9. [Mini-projeto: Analise de uma pequena loja](#9-mini-projeto-analise-de-uma-pequena-loja)
10. [Exercicios](#10-exercicios)
11. [Estrutura do repositorio](#11-estrutura-do-repositorio)
12. [Preparacao para Machine Learning](#12-preparacao-para-machine-learning)

---

## 1. Introducao

### O que vamos estudar neste modulo?

Este modulo e uma ponte entre **programacao em Python** e **Machine Learning**.

Antes de criar um modelo de IA, precisamos olhar para os dados e responder perguntas simples, mas fundamentais:

- O que esses dados representam?
- Existem erros?
- Existem valores muito fora do padrao?
- Qual e a media?
- Os valores sao parecidos entre si ou muito diferentes?
- Existe alguma relacao entre duas informacoes?
- Um grafico ajuda a enxergar melhor o problema?

Machine Learning nao comeca no algoritmo. Machine Learning comeca com dados.

### Objetivos do modulo

Ao final desta aula, voce devera ser capaz de:

- Diferenciar **dados** de **informacao**.
- Entender o que sao dados estruturados.
- Ler arquivos CSV com Python.
- Calcular media, mediana, moda, minimo, maximo e amplitude.
- Construir frequencias e interpretar quartis e percentis.
- Entender variabilidade e desvio padrao de forma intuitiva.
- Identificar possiveis outliers.
- Criar graficos simples com `matplotlib`.
- Interpretar resultados com pensamento critico.
- Entender por que estatistica e importante antes de Machine Learning.

### Por que isso importa?

Imagine uma loja que anotou todas as vendas do mes.

Uma lista de vendas sozinha pode parecer apenas um monte de linhas. Mas, quando analisamos os dados, conseguimos descobrir:

- Qual produto vendeu mais.
- Qual produto gerou mais dinheiro.
- Qual foi o valor medio das vendas.
- Se houve um dia fora do normal.
- Se existe algum padrao de comportamento.

Essas respostas ajudam pessoas e empresas a tomar decisoes melhores.

---

## 2. Primeiro contato com dependencias em Python

Antes de iniciar os assuntos de dados e estatistica, precisamos falar sobre um tema novo neste curso: **dependencias**.

Ate agora, boa parte dos nossos programas usou apenas recursos que ja vem com o Python. Neste modulo, pela primeira vez, vamos usar uma biblioteca externa: `matplotlib`, que serve para criar graficos.

### O que e uma biblioteca?

Uma biblioteca e um conjunto de codigo pronto que outras pessoas criaram para resolver problemas comuns.

Exemplos:

- `csv`: biblioteca para ler arquivos CSV.
- `statistics`: biblioteca para calcular estatisticas.
- `math`: biblioteca para operacoes matematicas.
- `matplotlib`: biblioteca para criar graficos.

Algumas bibliotecas ja vem com o Python. Outras precisam ser instaladas.

### Biblioteca interna x biblioteca externa

Bibliotecas internas fazem parte da instalacao padrao do Python.

```python
import csv
import statistics
import math
```

Essas bibliotecas normalmente nao precisam ser instaladas separadamente.

Bibliotecas externas precisam ser baixadas da internet e instaladas no ambiente do projeto.

```python
import matplotlib.pyplot as plt
```

Se `matplotlib` nao estiver instalado, o Python pode mostrar um erro parecido com:

```text
ModuleNotFoundError: No module named 'matplotlib'
```

Esse erro nao significa que seu codigo esta necessariamente errado. Ele pode significar apenas que a dependencia ainda nao foi instalada.

### O que e uma dependencia?

Uma dependencia e uma biblioteca que o projeto precisa para funcionar.

Neste modulo, a principal dependencia externa e:

```text
matplotlib
```

Usamos `matplotlib` para criar:

- Graficos de barras.
- Graficos de linhas.
- Graficos de pizza.
- Histogramas.
- Graficos de dispersao.

### O problema de instalar tudo no computador inteiro

Uma primeira ideia seria instalar bibliotecas diretamente no Python do computador. Mas isso pode causar problemas:

- Projetos diferentes podem precisar de versoes diferentes da mesma biblioteca.
- Uma instalacao pode quebrar outra.
- O computador pode ficar desorganizado.
- Em alguns sistemas, o Python global nem permite instalacoes diretas.

Por isso, projetos Python costumam usar um **ambiente virtual**.

### O que e um ambiente virtual?

Um ambiente virtual e uma pasta separada que guarda as bibliotecas de um projeto.

Neste repositorio, usamos a pasta:

```text
.venv/
```

Pense no ambiente virtual como uma "caixa" do projeto:

- O projeto usa as bibliotecas dentro dessa caixa.
- Outros projetos podem ter suas proprias caixas.
- As dependencias ficam organizadas.
- Fica mais facil repetir o ambiente em outro computador.

### Criando o ambiente virtual

Na raiz do repositorio, execute:

```bash
python3 -m venv .venv
```

Esse comando cria a pasta `.venv`.

Voce nao precisa editar essa pasta manualmente. Ela e gerenciada pelo Python e pelo `pip`.

### Ativando o ambiente virtual

No macOS ou Linux:

```bash
source .venv/bin/activate
```

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Quando o ambiente esta ativo, o terminal geralmente mostra algo como:

```text
(.venv)
```

Isso indica que os comandos `python` e `pip` estao usando o ambiente do projeto.

### O que e pip?

`pip` e o instalador de pacotes do Python.

Com ele, instalamos bibliotecas externas:

```bash
python -m pip install matplotlib
```

Neste projeto, usamos uma forma ainda melhor: instalar tudo a partir do arquivo `requirements.txt`.

### O que e requirements.txt?

O arquivo `requirements.txt` lista as dependencias do projeto.

Neste repositorio, ele contem:

```text
matplotlib==3.11.0
```

Isso significa:

- Instale a biblioteca `matplotlib`.
- Use a versao `3.11.0`.

Fixar a versao ajuda a evitar surpresas. Se todos usam a mesma versao, fica mais facil reproduzir os exemplos.

### Instalando as dependencias do projeto

Com o ambiente virtual ativado, execute:

```bash
python -m pip install -r requirements.txt
```

Esse comando le o arquivo `requirements.txt` e instala as bibliotecas necessarias.

### Como executar os exemplos

Depois de ativar o ambiente e instalar as dependencias:

```bash
python aula/01-o-que-sao-dados.py
python aula/02-estatistica-descritiva.py
python aula/03-distribuicao-e-variabilidade.py
python aula/04-outliers.py
python aula/05-correlacao.py
python aula/06-visualizacao.py
python aula/07-mini-projeto.py
```

Para executar um exercicio:

```bash
python exercicios/exercicio-01.py
```

### Como saber se matplotlib esta instalado?

Execute:

```bash
python -c "import matplotlib; print(matplotlib.__version__)"
```

Se aparecer uma versao, a biblioteca esta instalada.

Exemplo:

```text
3.11.0
```

### Gerenciadores de dependencia

Em Python, existem varias ferramentas para gerenciar dependencias.

Neste curso, vamos usar:

- `venv`: cria o ambiente virtual.
- `pip`: instala bibliotecas.
- `requirements.txt`: registra as bibliotecas do projeto.

No mercado, voce tambem pode encontrar outras ferramentas, como:

- Poetry
- Pipenv
- Conda

Mas, para iniciantes, `venv` + `pip` + `requirements.txt` e uma combinacao simples, profissional e suficiente para este modulo.

### Boas praticas

- Crie um ambiente virtual por projeto.
- Nao envie a pasta `.venv` para o Git.
- Registre dependencias no `requirements.txt`.
- Ative o ambiente antes de executar os scripts.
- Leia mensagens de erro com calma.

Neste repositorio, a pasta `.venv/` esta no `.gitignore`, porque ela pertence ao computador local e pode ser recriada quando necessario.

---

## 3. O que sao dados

📁 **Arquivo de exemplo:** [`aula/01-o-que-sao-dados.py`](aula/01-o-que-sao-dados.py)

### Dados x informacao

Dados sao registros brutos.

Exemplos:

```text
35
112
2026-01-15
Caderno
```

Sozinhos, esses valores podem nao dizer muita coisa.

Informacao e o significado que criamos a partir dos dados.

Exemplo:

```text
Dado: 35
Dado: 112
Informacao: em um dia de 35 graus, foram vendidos 112 sorvetes.
```

### Dados estruturados

Dados estruturados sao organizados em linhas e colunas, como uma planilha.

Exemplo:

| data | produto | quantidade | preco_unitario |
|------|---------|------------|----------------|
| 2026-01-02 | Caderno | 4 | 18.90 |
| 2026-01-02 | Caneta | 12 | 3.50 |
| 2026-01-03 | Mochila | 1 | 89.90 |

Cada linha representa um registro. Cada coluna representa uma caracteristica.

### Variaveis categoricas e numericas

Cada coluna de uma tabela representa uma **variavel**. Antes de calcular uma
estatistica, precisamos identificar o que essa variavel representa. O fato de
um valor estar escrito com numeros nao garante que ele seja numerico para fins
de calculo.

#### Variaveis categoricas

Variaveis categoricas representam grupos, rotulos ou qualidades:

- **Nominais:** nao possuem uma ordem natural, como produto, cidade, cor ou
  forma de pagamento.
- **Ordinais:** possuem uma ordem, como satisfacao baixa, media ou alta, mas a
  distancia entre as categorias nao e necessariamente mensuravel.

Um codigo de cliente como `1025` continua sendo categorico: somar ou calcular a
media dos codigos nao produz uma informacao util.

#### Variaveis numericas

Variaveis numericas representam quantidades ou medidas:

- **Discretas:** normalmente resultam de uma contagem e assumem valores
  separados, como quantidade de produtos ou numero de estudantes.
- **Continuas:** resultam de uma medicao e podem assumir valores intermediarios,
  como preco, altura, temperatura ou tempo.

| Variavel | Tipo | Resumos adequados |
|---|---|---|
| Produto | Categorica nominal | Frequencias e moda |
| Nivel de satisfacao | Categorica ordinal | Frequencias, moda e ordem das categorias |
| Quantidade vendida | Numerica discreta | Media, mediana, frequencias e variabilidade |
| Preco | Numerica continua | Media, mediana, desvio padrao e IQR |
| Codigo do cliente | Categorica nominal | Frequencias, nao media |

O tipo da variavel depende do significado, nao apenas do tipo usado pelo
Python. Uma coluna pode conter `int` e ainda representar categorias.

### Exemplos do dia a dia

Dados aparecem em muitas situacoes:

- Notas de estudantes.
- Vendas de uma loja.
- Temperatura de uma cidade.
- Tempo de estudo.
- Cliques em um site.
- Mensagens em uma rede social.
- Cadastros de clientes.

### Por que empresas coletam dados?

Empresas coletam dados para:

- Entender clientes.
- Melhorar produtos.
- Prever demanda.
- Evitar desperdicio.
- Medir resultados.
- Automatizar decisoes.

Mas existe uma responsabilidade importante: dados representam pessoas, comportamentos e contextos. Usar dados sem cuidado pode gerar decisoes injustas ou perigosas.

### Por que IA depende de dados?

Modelos de IA aprendem observando exemplos.

Se os exemplos forem ruins, incompletos ou enviesados, o modelo pode aprender padroes ruins.

Por isso, antes de pensar em Machine Learning, precisamos aprender a perguntar:

- Os dados fazem sentido?
- Os dados estao completos?
- Existem erros?
- A amostra representa a realidade?
- Estamos interpretando corretamente?

### Exemplo em Python

```python
vendas = [
    {"produto": "Caderno", "quantidade": 4, "preco": 18.90},
    {"produto": "Caneta", "quantidade": 12, "preco": 3.50},
    {"produto": "Mochila", "quantidade": 1, "preco": 89.90},
]

for venda in vendas:
    total = venda["quantidade"] * venda["preco"]
    print(venda["produto"], "- total vendido: R$", round(total, 2))
```

Para executar:

```bash
python aula/01-o-que-sao-dados.py
```

### Ideia principal

Dados sao o ponto de partida. Informacao nasce quando interpretamos esses dados com contexto.

---

## 4. Estatistica descritiva

📁 **Arquivo de exemplo:** [`aula/02-estatistica-descritiva.py`](aula/02-estatistica-descritiva.py)

Estatistica descritiva serve para resumir dados.

Ela ajuda a responder perguntas como:

- Quantos valores existem?
- Qual e a soma?
- Qual e o valor medio?
- Qual valor fica no centro?
- Qual valor aparece mais?
- Qual e o menor valor?
- Qual e o maior valor?
- Qual e a distancia entre menor e maior?

### Exemplo de lista de notas

```python
notas = [8.5, 7.0, 9.0, 6.5, 8.0, 7.5, 9.5, 5.0, 8.0]
```

### Contagem

Contagem e a quantidade de itens.

```python
contagem = len(notas)
```

Se a lista tem 9 notas, a contagem e 9.

### Soma

Soma e o total de todos os valores.

```python
soma = sum(notas)
```

### Media

Media e a soma dividida pela quantidade.

```python
media = sum(notas) / len(notas)
```

A media e util, mas pode ser afetada por valores extremos.

### Mediana

Mediana e o valor central quando os dados estao ordenados.

```python
notas_ordenadas = sorted(notas)
```

Se a quantidade de valores for impar, a mediana e o valor do meio.  
Se for par, a mediana e a media dos dois valores centrais.

A mediana costuma ser mais resistente a outliers.

### Moda

Moda e o valor que mais aparece.

Exemplo:

```python
[7, 8, 8, 9, 10]
```

A moda e `8`.

Um conjunto pode ter duas ou mais modas. Se nenhum valor se repete, costuma-se
dizer que nao ha moda. Em Python, `statistics.multimode()` permite obter todas
as modas:

```python
modas = statistics.multimode(notas)
```

### Frequencias

Frequencia absoluta e o numero de vezes que um valor aparece. Frequencia
relativa e a proporcao desse valor no conjunto.

```python
frequencias = {}

for nota in notas:
    frequencias[nota] = frequencias.get(nota, 0) + 1

for nota, quantidade in frequencias.items():
    percentual = quantidade / len(notas) * 100
    print(nota, quantidade, percentual)
```

A frequencia acumulada soma as frequencias ate determinado valor e ajuda a
responder perguntas como "quantos estudantes tiraram ate 7?". Para que a
acumulacao tenha sentido, percorremos os valores em ordem:

```python
frequencia_acumulada = 0

for nota in sorted(frequencias):
    frequencia_acumulada += frequencias[nota]
    print(nota, frequencia_acumulada)
```

### Minimo, maximo e amplitude

```python
menor = min(notas)
maior = max(notas)
amplitude = maior - menor
```

A amplitude mostra a distancia entre o maior e o menor valor.
Como utiliza apenas os dois extremos, ela e muito sensivel a outliers.

### Quartis, percentis e resumo de cinco numeros

Percentis dividem os dados ordenados em cem partes. Quartis sao percentis
especificos:

- `Q1` corresponde ao percentil 25.
- `Q2` corresponde ao percentil 50 e e a mediana.
- `Q3` corresponde ao percentil 75.

O resumo de cinco numeros e formado por minimo, Q1, mediana, Q3 e maximo. Ele
ajuda a enxergar centro, espalhamento e assimetria sem depender apenas da media.

### Como `statistics.quantiles()` calcula os quartis

A funcao `statistics.quantiles()` primeiro ordena os dados e depois encontra os
pontos que dividem essa sequencia. O parametro `n=4` pede a divisao em quatro
partes e, por isso, a funcao devolve os tres pontos de corte: Q1, Q2 e Q3.

```python
import statistics

vendas = [1, 80, 95, 100, 105, 90, 110, 500]

q1, q2, q3 = statistics.quantiles(
    vendas,
    n=4,
    method="inclusive",
)
```

Os dados ordenados ficam assim:

```text
valor:   1   80   90   95   100   105   110   500
indice:  0    1    2    3     4     5     6     7
```

Com `method="inclusive"`, o menor e o maior valor sao tratados como os extremos
de 0% e 100% do conjunto. Para encontrar a posicao de um percentil, usamos:

$$
posicao = p \times (N - 1)
$$

Nessa formula:

- $p$ e o percentil escrito entre 0 e 1;
- $N$ e a quantidade de valores;
- os indices comecam em zero, como nas listas do Python.

Para Q1, usamos $p = 0{,}25$. Como existem oito valores:

$$
posicao\ de\ Q1 = 0{,}25 \times (8 - 1) = 1{,}75
$$

A posicao `1,75` fica entre o indice 1, que contem `80`, e o indice 2, que
contem `90`. A parte decimal `0,75` informa que devemos percorrer 75% da
distancia entre esses valores:

$$
Q1 = 80 + 0{,}75 \times (90 - 80) = 87{,}5
$$

Esse calculo entre dois pontos e chamado de **interpolacao linear**. Repetindo o
processo:

| Quartil | Percentil | Posicao | Calculo | Resultado |
|---|---:|---:|---|---:|
| Q1 | 25% | 1,75 | $80 + 0{,}75 \times (90-80)$ | 87,5 |
| Q2 | 50% | 3,50 | $95 + 0{,}50 \times (100-95)$ | 97,5 |
| Q3 | 75% | 5,25 | $105 + 0{,}25 \times (110-105)$ | 106,25 |

Assim, o resultado da funcao e:

```python
print(q1, q2, q3)
# 87.5 97.5 106.25
```

Quando a posicao e um numero inteiro, nao e preciso interpolar: usamos
diretamente o valor daquele indice.

### Por que informar `method="inclusive"`?

Nao existe uma unica convencao universal para calcular quartis em conjuntos
finitos. Bibliotecas, calculadoras e livros podem escolher posicoes ou formas de
interpolacao diferentes, especialmente quando ha poucos dados.

O modulo `statistics` oferece dois metodos:

- `inclusive`: considera o menor e o maior valor como pertencentes aos extremos
  de 0% e 100% da populacao observada;
- `exclusive`: trata os dados como uma amostra de uma populacao maior e estima
  os cortes sem incluir os extremos dessa mesma forma.

Neste material usaremos `method="inclusive"` para manter uma convencao
explicita e coerente entre os exemplos, o exercicio de outliers e o
mini-projeto. Isso nao significa que os outros metodos estejam errados; significa
que resultados calculados com convencoes diferentes nao devem ser comparados
sem antes verificar qual metodo foi usado.

Para qualquer lista chamada `notas`, o mesmo calculo pode ser feito assim:

```python
q1, mediana, q3 = statistics.quantiles(
    notas,
    n=4,
    method="inclusive",
)
```

### Dados ausentes e tamanho valido

Um valor esta ausente quando deveria existir, mas nao foi registrado. Em Python,
ele pode aparecer como `None`; em um CSV, pode aparecer como uma celula vazia.
Ausente nao significa zero:

- `0` e um valor observado e pode significar nenhuma venda;
- `None` ou `""` significa que nao conhecemos o valor;
- substituir automaticamente um ausente por zero altera media, mediana e
  distribuicao.

Considere cinco registros:

```python
notas = [8.0, None, 7.5, 9.0, None]
```

Existem cinco registros, mas somente tres notas validas:

```python
notas_validas = []

for nota in notas:
    if nota is not None:
        notas_validas.append(nota)

quantidade_registros = len(notas)
tamanho_valido = len(notas_validas)
media_valida = statistics.mean(notas_validas)

print("Registros:", quantidade_registros)  # 5
print("Notas validas:", tamanho_valido)    # 3
print("Media:", media_valida)              # 8.166...
```

O tamanho valido deve acompanhar o resultado:

> A media foi 8,17, calculada com 3 das 5 observacoes.

Cada coluna pode ter um tamanho valido diferente. Se altura estiver preenchida
em 20 linhas e peso em apenas 17, a media de cada variavel usa um `n` diferente.
Para analisar a relacao entre altura e peso, somente linhas que tenham os dois
valores formam pares validos.

Antes de excluir ou preencher um valor ausente, investigue:

1. O campo nao se aplica ou houve falha no registro?
2. Quantos valores estao ausentes e em quais grupos?
3. A ausencia pode estar relacionada ao proprio fenomeno estudado?
4. A exclusao muda muito o tamanho ou a composicao da amostra?

As opcoes mais comuns sao corrigir na fonte, excluir da analise especifica ou
preencher por uma regra justificada. Preencher pela media ou mediana e chamado
de **imputacao**, mas reduz artificialmente a variabilidade e nao deve ser feito
automaticamente. Toda decisao precisa ser documentada.

Ao ler um CSV, valide antes de converter:

```python
texto = linha["grade"].strip()

if texto != "":
    notas_validas.append(float(texto))
```

Funcoes tambem possuem requisitos mínimos. `statistics.mean()` exige pelo menos
um valor e `statistics.stdev()` exige pelo menos dois:

```python
if len(notas_validas) >= 2:
    media = statistics.mean(notas_validas)
    desvio = statistics.stdev(notas_validas)
else:
    print("Dados validos insuficientes para calcular o desvio padrao.")
```

### Antes de calcular

- Confirme se a variavel e categorica ou numerica.
- Verifique valores ausentes, invalidos e duplicados.
- Informe o tamanho valido usado em cada resultado.
- Escolha medidas coerentes com a forma da distribuicao.
- Mantenha a unidade e o contexto junto da estatistica.

### Usando statistics

O Python tem uma biblioteca interna chamada `statistics`.

```python
import statistics

print(statistics.mean(notas))
print(statistics.median(notas))
print(statistics.multimode(notas))
```

### Por que aprender manualmente antes?

Funcoes prontas sao uteis, mas entender a logica e essencial.

Quando voce entende o calculo manual:

- Consegue interpretar melhor o resultado.
- Consegue perceber erros.
- Consegue explicar sua analise.
- Fica mais preparado(a) para Machine Learning.

Para executar:

```bash
python aula/02-estatistica-descritiva.py
```

---

## 5. Distribuicao e variabilidade

📁 **Arquivo de exemplo:** [`aula/03-distribuicao-e-variabilidade.py`](aula/03-distribuicao-e-variabilidade.py)

### O que e distribuicao?

Distribuicao e a forma como os valores aparecem em um conjunto de dados.

Compare:

```python
turma_a = [7, 7, 8, 8, 8, 9, 9]
turma_b = [2, 5, 7, 8, 9, 12, 13]
```

As duas turmas podem ter a mesma media, mas comportamentos muito diferentes.

Na Turma A, as notas estao proximas.  
Na Turma B, as notas estao mais espalhadas.

### O que e variabilidade?

Variabilidade indica o quanto os valores mudam entre si.

Baixa variabilidade:

```text
50, 51, 50, 52, 49
```

Alta variabilidade:

```text
20, 80, 15, 90, 45
```

As duas listas podem ter medias parecidas, mas representam realidades diferentes.

### Variancia, de forma intuitiva

Variancia mede espalhamento.

Ela e calculada a partir das diferencas entre cada valor e a media. Essas
diferencas sao elevadas ao quadrado para que valores abaixo e acima da media
nao se anulem. Por isso, a unidade da variancia tambem fica ao quadrado: se os
dados estao em reais, a variancia fica em reais ao quadrado.

> Quanto maior a variancia, mais espalhados estao os dados.

### Desvio padrao

Desvio padrao tambem mede espalhamento, mas costuma ser mais facil de interpretar
porque e expresso na mesma unidade dos dados. Se os valores representam reais,
por exemplo, o desvio padrao tambem sera apresentado em reais.

Ele e a raiz quadrada da variancia. A formula e a funcao Python utilizadas
dependem de os dados representarem uma populacao completa ou apenas uma
amostra.

#### Desvio padrao populacional: `statistics.pstdev()`

Use quando a lista contem **todos os elementos da populacao** que queremos
analisar. A formula divide a soma por $N$:

$$
\sigma = \sqrt{\frac{\sum_{i=1}^{N}(x_i-\mu)^2}{N}}
$$

Implementacao correspondente:

```python
import statistics

desvio_populacional = statistics.pstdev(notas)
```

Nessa formula, $x_i$ e cada valor, $\mu$ e a media populacional, $N$ e a
quantidade total de valores e $\sigma$ e o desvio padrao populacional.

#### Desvio padrao amostral: `statistics.stdev()`

Use quando a lista contem apenas **uma amostra de uma populacao maior**. A
formula divide a soma por $n-1$:

$$
s = \sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}
$$

Implementacao correspondente:

```python
import statistics

desvio_amostral = statistics.stdev(notas)
```

Nessa formula, $x_i$ e cada valor, $\bar{x}$ e a media amostral, $n$ e o
tamanho da amostra e $s$ e o desvio padrao amostral. A divisao por $n-1$ ajuda
a corrigir a estimativa da variabilidade da populacao.

Em resumo:

- `statistics.pstdev(notas)` usa a formula populacional, com divisao por $N$.
- `statistics.stdev(notas)` usa a formula amostral, com divisao por $n-1$.

`statistics.stdev()` precisa de pelo menos dois valores. Antes de calcular uma
medida, confira se ha dados validos suficientes.

Interpretacao simples:

- Desvio baixo: valores proximos da media.
- Desvio medio: valores com alguma variacao.
- Desvio alto: valores muito espalhados.

Essa interpretacao sempre depende da escala e do contexto. Um desvio padrao de
10 pode ser alto para notas de 0 a 100, mas baixo para salarios de milhares de
reais.

### Coeficiente de variacao

Para comparar a variabilidade relativa de conjuntos medidos na mesma escala de
razao, podemos calcular o **coeficiente de variacao (CV)**:

$$
CV = \frac{s}{\bar{x}} \times 100
$$

Exemplo: se a media das vendas e R$ 200 e o desvio padrao e R$ 30:

$$
CV = \frac{30}{200} \times 100 = 15\%
$$

Isso significa que o desvio padrao corresponde a 15% da media. Quanto maior o
percentual, maior e a variabilidade relativa dos dados.

Em Python:

```python
media = statistics.mean(vendas)
desvio = statistics.stdev(vendas)
coeficiente_variacao = (desvio / media) * 100
```

O CV nao e um "percentual da variancia": ele expressa o desvio padrao como
percentual da media. Deve ser usado com cuidado quando a media e igual, muito
proxima de zero ou negativa. Tambem nao e adequado para escalas cujo zero e
arbitrario, como temperatura em graus Celsius. Os limites para classificar um
CV como baixo, medio ou alto dependem da area analisada.

### Forma da distribuicao

Alem do centro e do espalhamento, observe como os valores se distribuem. Duas
listas podem ter tamanhos parecidos e exigir medidas diferentes por causa de
sua forma.

#### Distribuicao simetrica

Em uma distribuicao aproximadamente simetrica, os lados possuem formatos
parecidos em torno do centro. Media e mediana tendem a ficar proximas:

```python
simetrica = [2, 3, 4, 5, 6, 7, 8]

print(statistics.mean(simetrica))    # 5
print(statistics.median(simetrica))  # 5
```

#### Assimetria a direita

Na assimetria a direita, a maior parte dos valores esta na regiao mais baixa e
alguns valores altos formam uma cauda longa para a direita:

```text
valores:  2, 3, 3, 4, 4, 5,                         20
                                                    └── cauda direita
```

```python
assimetrica_direita = [2, 3, 3, 4, 4, 5, 20]

print(round(statistics.mean(assimetrica_direita), 2))  # 5.86
print(statistics.median(assimetrica_direita))           # 4
```

O valor `20` puxa a media para cima. Salarios, tempos de espera, precos e vendas
frequentemente apresentam esse formato.

#### Assimetria a esquerda

Na assimetria a esquerda, alguns valores baixos formam a cauda longa:

```text
-10,                         5, 6, 6, 7, 7, 8
 └── cauda esquerda
```

```python
assimetrica_esquerda = [-10, 5, 6, 6, 7, 7, 8]

print(round(statistics.mean(assimetrica_esquerda), 2))  # 4.14
print(statistics.median(assimetrica_esquerda))           # 6
```

O valor `-10` puxa a media para baixo.

Em geral, mas nao como uma regra infalivel:

| Forma | Relacao comum | Resumo frequentemente mais adequado |
|---|---|---|
| Aproximadamente simetrica, sem extremos fortes | Media proxima da mediana | Media e desvio padrao |
| Assimetrica a direita | Media maior que a mediana | Mediana e IQR |
| Assimetrica a esquerda | Media menor que a mediana | Mediana e IQR |

Media e mediana, sozinhas, nao provam a forma da distribuicao. Para avaliar a
forma, combine resumo numerico, histograma, boxplot e conhecimento do contexto.

### Comparando as formas visualmente

Um histograma agrupa valores em intervalos e mostra quantos registros aparecem
em cada faixa:

```python
import matplotlib.pyplot as plt

distribuicoes = [
    ("Simetrica", simetrica),
    ("Assimetrica a direita", assimetrica_direita),
    ("Assimetrica a esquerda", assimetrica_esquerda),
]

figura, eixos = plt.subplots(1, 3, figsize=(12, 3))

for eixo, (titulo, valores) in zip(eixos, distribuicoes):
    eixo.hist(valores, bins=7, edgecolor="black")
    eixo.axvline(
        statistics.mean(valores),
        color="red",
        linestyle="--",
        label="Media",
    )
    eixo.axvline(
        statistics.median(valores),
        color="green",
        linestyle=":",
        label="Mediana",
    )
    eixo.set_title(titulo)
    eixo.legend()

plt.tight_layout()
plt.show()
```

As linhas permitem observar como a media se desloca na direcao da cauda,
enquanto a mediana permanece mais resistente aos valores extremos.

### Por que isso importa?

Imagine duas lojas:

```text
Loja A: vende quase sempre R$ 100 por dia.
Loja B: vende R$ 20 em alguns dias e R$ 180 em outros.
```

As duas podem ter a mesma media, mas a Loja B e muito mais instavel.

Machine Learning tambem sofre com dados muito variaveis ou mal distribuidos. Por isso, entender a distribuicao ajuda a preparar melhor os dados.

Para executar:

```bash
python aula/03-distribuicao-e-variabilidade.py
```

---

## 6. Outliers

📁 **Arquivo de exemplo:** [`aula/04-outliers.py`](aula/04-outliers.py)

### O que sao outliers?

Outliers sao valores muito fora do padrao.

Exemplos:

- Um salario de R$ 30.000 em uma lista de salarios entre R$ 1.400 e R$ 1.900.
- Uma venda de R$ 1.000 em uma loja que normalmente vende R$ 100 por registro.
- Uma nota `100` em uma prova que vai de `0` a `10`.

### Outlier pode ser erro?

Sim.

Pode ser:

- Erro de digitacao.
- Problema no sistema.
- Dado duplicado.
- Valor real, mas raro.
- Evento especial, como uma promocao.

### Outlier deve ser removido?

Nao automaticamente.

Antes de remover, pergunte:

- Esse valor e impossivel?
- Esse valor e possivel, mas raro?
- Existe explicacao no contexto?
- Remover esse valor esconderia uma informacao importante?

### Outlier estatistico x valor invalido

Uma regra de outliers compara um valor com o restante da distribuicao. Uma
regra de negocio verifica se o valor faz sentido no problema. Sao verificacoes
diferentes e devem ser usadas em conjunto.

Por exemplo, uma nota `11` e invalida em uma prova de `0` a `10`, mesmo que uma
regra estatistica nao a sinalize. Da mesma forma, uma venda negativa pode ser
invalida ou representar um estorno, dependendo de como o sistema registra a
operacao.

```python
notas_invalidas = []

for nota in notas:
    if nota < 0 or nota > 10:
        notas_invalidas.append(nota)
```

Primeiro valide formato, faixa permitida, valores ausentes e duplicidades.
Depois use IQR, boxplot ou outro criterio para investigar valores incomuns que
ainda sejam possiveis no dominio.

### Impacto na media

Compare:

```python
salarios_sem_outlier = [1400, 1500, 1600, 1700, 1800, 1900]
salarios_com_outlier = [1400, 1500, 1600, 1700, 1800, 1900, 30000]
```

O salario executivo puxa a media para cima.

Isso pode gerar uma conclusao enganosa:

> "A maioria das pessoas ganha bem."

Mas talvez a maioria continue ganhando perto de R$ 1.600.

### Media x mediana com outliers

A media costuma ser sensivel a valores extremos.  
A mediana costuma ser mais resistente.

Por isso, em alguns problemas, a mediana representa melhor a realidade do grupo.

### Boxplot para identificar possiveis outliers

O boxplot, ou diagrama de caixa, resume a distribuicao dos dados usando a
mediana e os quartis. Ele facilita a visualizacao da concentracao, da assimetria
e de valores que estao muito afastados do restante do conjunto.

Um criterio comum utiliza o intervalo interquartil:

$$
IQR = Q3 - Q1
$$

- $Q1$ e o primeiro quartil, associado ao percentil 25.
- $Q3$ e o terceiro quartil, associado ao percentil 75.
- $IQR$ representa a metade central dos dados.

As cercas usadas para procurar possiveis outliers sao calculadas assim:

$$
Limite\ inferior = Q1 - 1{,}5 \times IQR
$$

$$
Limite\ superior = Q3 + 1{,}5 \times IQR
$$

Valores fora dessas cercas aparecem como pontos isolados e sao considerados
**possiveis outliers**. Os bigodes normalmente terminam nos valores observados
mais extremos que ainda estao dentro das cercas, e nao necessariamente nos
valores exatos calculados pelas formulas.

O grafico ajuda a detectar valores que merecem investigacao, mas nao prova que
sejam erros nem determina automaticamente que devam ser removidos.

### Calculando os limites do IQR em Python

Neste material usaremos `method="inclusive"` para deixar explicita a convencao
de calculo dos quartis. Outras bibliotecas ou outros metodos de interpolacao
podem produzir resultados ligeiramente diferentes, principalmente com poucos
dados.

```python
import statistics

vendas = [1, 80, 90, 95, 100, 105, 110, 500]

q1, mediana, q3 = statistics.quantiles(
    vendas,
    n=4,
    method="inclusive",
)
iqr = q3 - q1
limite_inferior = q1 - (1.5 * iqr)
limite_superior = q3 + (1.5 * iqr)

possiveis_outliers = []
for venda in vendas:
    if venda < limite_inferior or venda > limite_superior:
        possiveis_outliers.append(venda)
```

Nesse exemplo, o IQR identifica os dois lados: `1` e `500`.

### Comparacao com media mais ou menos dois desvios

Outro criterio encontrado em materiais introdutorios usa:

$$
Limite\ inferior = \bar{x} - 2s
$$

$$
Limite\ superior = \bar{x} + 2s
$$

Para verificar os dois lados, a condicao precisaria ser:

```python
if valor < limite_inferior or valor > limite_superior:
    possiveis_outliers.append(valor)
```

Calcular apenas `media + 2 * desvio` nunca detecta outliers inferiores. Mesmo
com os dois limites, esse criterio pode falhar: os proprios extremos alteram a
media e aumentam o desvio padrao, escondendo outros valores extremos. Esse
efeito e chamado de **mascaramento**.

Na lista `[1, 80, 90, 95, 100, 105, 110, 500]`, por exemplo:

- O IQR sinaliza `1` e `500`.
- Media mais ou menos dois desvios sinaliza apenas `500`.

O criterio baseado em media e desvio e mais apropriado quando a distribuicao e
aproximadamente simetrica e nao esta fortemente contaminada por extremos. O IQR
e mais robusto, mas tambem nao e uma prova universal: distribuicoes muito
assimetricas ou de cauda longa podem produzir pontos legitimos fora das cercas.

Por isso, a sequencia recomendada e:

1. Detectar valores que merecem investigacao.
2. Conferir a origem e o contexto dos registros.
3. Decidir se o valor e erro, evento raro ou parte legitima da distribuicao.
4. Documentar qualquer correcao ou remocao.

Exemplo com Python:

```python
import matplotlib.pyplot as plt

vendas = [1, 80, 90, 95, 100, 105, 110, 500]

plt.boxplot(vendas)
plt.ylabel("Valor das vendas")
plt.title("Distribuicao das vendas")
plt.show()
```

Para executar:

```bash
python aula/04-outliers.py
```

---

## 7. Correlacao

📁 **Arquivo de exemplo:** [`aula/05-correlacao.py`](aula/05-correlacao.py)

### O que e correlacao?

Correlacao e uma relacao entre duas variaveis.

Ela ajuda a observar se duas coisas parecem mudar juntas.

### Correlacao positiva

Quando uma variavel aumenta e a outra tende a aumentar tambem.

Exemplo:

```text
Mais horas de estudo -> notas maiores
```

### Correlacao negativa

Quando uma variavel aumenta e a outra tende a diminuir.

Exemplo:

```text
Temperatura sobe -> venda de chocolate quente cai
```

### Sem correlacao clara

Quando nao conseguimos ver um padrao evidente.

Exemplo:

```text
Numero do sapato -> nota em matematica
```

### Grafico de dispersao

Um grafico de dispersao mostra pontos em um plano.

Cada ponto representa dois valores:

- Valor no eixo X.
- Valor no eixo Y.

Exemplo em Python:

```python
import matplotlib.pyplot as plt

temperatura = [22, 24, 26, 28, 30]
vendas_sorvete = [38, 47, 58, 67, 80]

plt.scatter(temperatura, vendas_sorvete)
plt.show()
```

### Correlacao nao e causalidade

Esta e uma das ideias mais importantes do modulo.

Se duas coisas acontecem juntas, isso nao prova que uma causa a outra.

Exemplo:

```text
Vendas de sorvete aumentam no verao.
Afogamentos tambem podem aumentar no verao.
```

Isso nao significa que sorvete causa afogamento. Pode existir uma terceira variavel: calor, ferias, praia, piscina, mais pessoas na rua.

Em dados, conclusoes apressadas podem ser perigosas.

Para executar:

```bash
python aula/05-correlacao.py
```

---

## 8. Visualizacao de dados

📁 **Arquivo de exemplo:** [`aula/06-visualizacao.py`](aula/06-visualizacao.py)

Graficos ajudam a transformar numeros em imagens.

Mas graficos tambem podem enganar. Por isso, precisamos escolher o grafico certo e interpretar com cuidado.

### Grafico de barras

Use para comparar categorias.

Exemplos:

- Quantidade vendida por produto.
- Numero de estudantes por turma.
- Total de chamados por setor.

```python
plt.bar(produtos, quantidades)
```

Evite quando:

- Os dados representam evolucao no tempo.
- Existem categorias demais.

### Grafico de linhas

Use para acompanhar mudancas ao longo do tempo.

Exemplos:

- Vendas por dia.
- Temperatura por semana.
- Acessos por mes.

```python
plt.plot(dias, vendas, marker="o")
```

Evite quando:

- As categorias nao possuem ordem natural.
- Voce quer comparar poucos grupos independentes.

### Grafico de pizza

Use para mostrar partes de um todo.

Exemplo:

```python
plt.pie(participacao, labels=produtos, autopct="%1.0f%%")
```

Evite quando:

- Existem muitas categorias.
- As diferencas sao pequenas.
- O total nao representa 100%.

### Histograma

Use para entender a distribuicao de valores numericos.

Exemplos:

- Distribuicao de notas.
- Distribuicao de salarios.
- Distribuicao de valores de venda.

```python
plt.hist(notas, bins=5)
```

### Grafico de dispersao

Use para observar relacao entre duas variaveis.

Exemplos:

- Temperatura x vendas de sorvete.
- Horas de estudo x nota.
- Investimento em propaganda x vendas.

```python
plt.scatter(temperaturas, vendas_sorvete)
```

### Erros comuns em graficos

- Cortar o eixo para exagerar diferencas.
- Usar pizza com categorias demais.
- Esconder unidades de medida.
- Criar grafico bonito, mas dificil de ler.
- Confundir correlacao com causalidade.
- Escolher cores que dificultam a comparacao.

### Regra pratica

Antes de criar um grafico, pergunte:

> Qual pergunta eu quero responder?

O grafico deve ajudar a responder essa pergunta.

Para executar:

```bash
python aula/06-visualizacao.py
```

---

## 9. Mini-projeto: Analise de uma pequena loja

📁 **Arquivo de exemplo:** [`aula/07-mini-projeto.py`](aula/07-mini-projeto.py)

Agora vamos juntar tudo.

O mini-projeto simula uma tarefa real de analise de dados em uma pequena loja.

### Objetivo do projeto

Ler dados de vendas e responder perguntas como:

- Quanto a loja faturou?
- Qual foi o ticket medio?
- Qual produto gerou mais faturamento?
- Qual produto vendeu mais unidades?
- Existe alguma venda fora do padrao?
- Os graficos ajudam a enxergar melhor os dados?

### Dataset usado

📁 [`datasets/vendas.csv`](datasets/vendas.csv)

Colunas:

| coluna | significado |
|--------|-------------|
| `date` | data da venda |
| `product` | produto vendido |
| `quantity` | quantidade vendida |
| `unit_price` | preco unitario |

### Lendo CSV com Python

```python
import csv

with open("datasets/vendas.csv", newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        print(linha["product"], linha["quantity"])
```

`csv.DictReader` transforma cada linha em um dicionario.

Isso se conecta diretamente com o modulo anterior, onde estudamos listas e dicionarios.

### Analises feitas no projeto

O projeto calcula:

- Faturamento total.
- Ticket medio.
- Ticket mediano.
- Menor venda.
- Maior venda.
- Possiveis outliers.
- Faturamento por produto.
- Quantidade vendida por produto.

Tambem cria graficos:

- Barras de faturamento por produto.
- Barras de quantidade vendida por produto.
- Histograma dos valores de venda.
- Dispersao entre temperatura e vendas de sorvete.

### Conclusoes textuais

O codigo nao deve apenas calcular numeros. Ele tambem deve produzir conclusoes.

Exemplo:

```text
Produto com maior faturamento: Mochila
Produto com maior quantidade vendida: Lapis
Ha vendas muito acima do padrao. Investigue o contexto.
```

Essa parte e importante porque analise de dados nao e apenas programar. Tambem e comunicar o que foi encontrado.

Para executar:

```bash
python aula/07-mini-projeto.py
```

---

## 10. Exercicios

Agora e a sua vez.

Os exercicios estao na pasta [`exercicios/`](exercicios/). Cada arquivo tem um enunciado em comentarios e um espaco para voce escrever sua solucao.

### Exercicio 1 - Media

📁 [`exercicios/exercicio-01.py`](exercicios/exercicio-01.py)

Objetivo: calcular a media de uma lista de gastos.

### Exercicio 2 - Mediana

📁 [`exercicios/exercicio-02.py`](exercicios/exercicio-02.py)

Objetivo: ordenar uma lista e encontrar o valor central.

### Exercicio 3 - Moda

📁 [`exercicios/exercicio-03.py`](exercicios/exercicio-03.py)

Objetivo: descobrir qual produto aparece mais vezes.

### Exercicio 4 - Minimo e maximo

📁 [`exercicios/exercicio-04.py`](exercicios/exercicio-04.py)

Objetivo: encontrar o menor e o maior valor de uma lista.

### Exercicio 5 - Amplitude

📁 [`exercicios/exercicio-05.py`](exercicios/exercicio-05.py)

Objetivo: calcular a diferenca entre maior e menor valor.

### Exercicio 6 - Desvio padrao

📁 [`exercicios/exercicio-06.py`](exercicios/exercicio-06.py)

Objetivo: calcular e interpretar variancia amostral, desvio padrao e
coeficiente de variacao.

### Exercicio 7 - Outlier

📁 [`exercicios/exercicio-07.py`](exercicios/exercicio-07.py)

Objetivo: identificar possiveis outliers inferiores e superiores com IQR e
comparar o resultado com media mais ou menos dois desvios padrao.

### Exercicio 8 - Leitura de CSV

📁 [`exercicios/exercicio-08.py`](exercicios/exercicio-08.py)

Objetivo: ler `notas_turma.csv` e calcular a media da turma.

### Exercicio 9 - Grafico

📁 [`exercicios/exercicio-09.py`](exercicios/exercicio-09.py)

Objetivo: ler vendas e criar um grafico de barras.

### Exercicio 10 - Relatorio de analise

📁 [`exercicios/exercicio-10.py`](exercicios/exercicio-10.py)

Objetivo: ler dados, criar grafico de dispersao e escrever conclusoes.

### Gabarito

📁 [`gabarito/solucoes.py`](gabarito/solucoes.py)

Use o gabarito apenas depois de tentar resolver.

Para executar:

```bash
python gabarito/solucoes.py
```

---

## 11. Estrutura do repositorio

```text
.
├── README.md
├── requirements.txt
├── aula/
│   ├── 01-o-que-sao-dados.py
│   ├── 02-estatistica-descritiva.py
│   ├── 03-distribuicao-e-variabilidade.py
│   ├── 04-outliers.py
│   ├── 05-correlacao.py
│   ├── 06-visualizacao.py
│   └── 07-mini-projeto.py
├── datasets/
│   ├── vendas.csv
│   ├── notas_turma.csv
│   └── temperatura_vendas.csv
├── exercicios/
│   ├── exercicio-01.py
│   ├── exercicio-02.py
│   ├── exercicio-03.py
│   ├── exercicio-04.py
│   ├── exercicio-05.py
│   ├── exercicio-06.py
│   ├── exercicio-07.py
│   ├── exercicio-08.py
│   ├── exercicio-09.py
│   └── exercicio-10.py
└── gabarito/
    └── solucoes.py
```

### Bibliotecas usadas

Bibliotecas internas:

- `csv`
- `statistics`
- `math`

Biblioteca externa:

- `matplotlib`

Nao usamos `pandas`, `numpy`, `scipy` ou `sklearn` diretamente nas aulas, porque este modulo foca nos conceitos, nao em frameworks.

---

## 12. Preparacao para Machine Learning

No proximo modulo, voce vai estudar uma introducao ao Machine Learning.

Machine Learning usa dados para encontrar padroes e fazer previsoes. Mas um modelo nao entende o mundo sozinho. Ele aprende a partir dos exemplos que recebe.

Por isso, antes de treinar um modelo, precisamos investigar os dados.

### Perguntas antes de treinar uma IA

- Quais dados temos?
- O que cada coluna significa?
- Existem valores ausentes?
- Existem erros de digitacao?
- Existem outliers?
- A media representa bem os dados?
- A variabilidade e alta ou baixa?
- Existe correlacao entre variaveis?
- A amostra representa a realidade?
- Os dados podem ter vies?

### Estatistica como base para IA

Estatistica ajuda a:

- Resumir dados.
- Comparar grupos.
- Medir variabilidade.
- Encontrar valores estranhos.
- Observar padroes.
- Questionar conclusoes.

Essas habilidades aparecem o tempo todo em Machine Learning.

### Exemplo de conexao com ML

Imagine que queremos prever vendas de sorvete com base na temperatura.

Antes de criar qualquer modelo, precisamos analisar:

- A temperatura realmente parece se relacionar com vendas?
- Temos dados suficientes?
- Existem dias fora do padrao?
- Houve promocoes?
- Choveu?
- Era feriado?

Sem essa analise, o modelo pode aprender uma relacao incompleta ou enganosa.

### Pensamento critico final

Durante todo trabalho com dados, lembre-se:

- Correlacao nao e causalidade.
- Amostras pequenas podem enganar.
- Graficos podem manipular percepcao.
- Dados podem carregar vieses sociais.
- Erros de digitacao podem mudar conclusoes.
- Uma decisao automatizada pode afetar pessoas reais.

### Frase para levar para o proximo modulo

> Antes de pedir que uma IA aprenda com os dados, precisamos aprender a olhar para eles.

**Bons estudos e ate o Modulo 5 - Introducao ao Machine Learning.**
