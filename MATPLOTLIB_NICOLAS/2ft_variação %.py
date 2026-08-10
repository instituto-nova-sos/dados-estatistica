
import csv
import matplotlib.pyplot as plt

# ==========================================================
# LEITURA DO CSV
# ==========================================================

data_original = {}
data_simplificada = []

with open(file='MATPLOTLIB_NICOLAS/food_truck.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)









# =====================================================================================================================
# ALTERAR MODELO DE DATA  AA/MM/DD  ->   DD/MM
# =====================================================================================================================

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #                      | 
    for linha in leitor:                                        #                    | Nessa parte do código ele altera o formato da data do aquivo
        data = linha["date"]                                    #                    | CSV que está em AA/MM/DD e passa para DD/MM
        data_formatada = f"{data[8:10]}/{data[5:7]}"            #                    | 
                                                                #                    | 
        if data_formatada not in data_simplificada:             #                    | Aqui ele fala se data formatada(nossa data DD/MM) não está na
            data_simplificada.append(data_formatada)            #                    | nossa lista vazia (data_simplificada) ele vai adicionar a data
                                                                #                    | MM/DD nessa lista vazia assim garantindo que não seja repetida
        if data_formatada not in data_original:                 #                    | 
            data_original[data_formatada] = {}                  #                    | 
                                                                #                    | 
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      | 
                                                                                #    | 
        produto = linha["product"]                                              #    | O primero comando dessa área está criaando a variável produto
        quantidade = int(linha['quantity'])                                     #    | para todos os itens na linha "product"
                                                                                #    | E a quantidade também 
        if "combo" in produto:                                                  #    | 
            data_original[data_formatada]["combo"] = quantidade                 #    | Usando o combo como exemplo:
        elif "hamburguer" in produto or "hamburgue" in produto:                 #    | Se o combo está na linha de produto: é atendida (retorna True).
            data_original[data_formatada]["hamburgue"] = quantidade             #    | 1- O Python acessa a data atual dentro de data_original[data_formatada].
        elif "batata" in produto:                                               #    | 2-Ele cria a chave "combo" e grava nela o valor numérico armazenado em quantidade.
            data_original[data_formatada]["batata"] = quantidade                #    | 
        elif "refrigerante" in produto or "refri" in produto:                   #    | 
            data_original[data_formatada]["refrigerante"] = quantidade          #    | 
                                                                                #    |  
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      | 










# =====================================================================================================================
# SEPARANDO OS ITENS DA LISTA CSV EM LISTAS INDIVIDUAIS
# =====================================================================================================================

# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      | Essa parte do código pega os dados que processamos e cria 
                                                                          #    | uma lista separada para cada produto.
combo = []                                                                #    | 
hamburgue = []                                                            #    | 
batata = []                                                               #    | "for dia in data_simplificada" Funciona assim:
refrigerante = []                                                         #    | para cada dia na lista data_simplificada (que é o nosso 
                                                                          #    | que é o nosso conjunto de dias formatados), ele olha os dados
for dia in data_simplificada:                                             #    | daquele dia completo e os separa em listas individuais para
    combo.append(data_original[dia].get("combo", 0))                      #    | cada produto. Lembrando que a função .append() serve justamente 
    hamburgue.append(data_original[dia].get("hamburgue", 0))              #    | para adicionar um novo item ao final da lista.
    batata.append(data_original[dia].get("batata", 0))                    #    |  
    refrigerante.append(data_original[dia].get("refrigerante", 0))        #    |  
                                                                          #    | 
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      | 
#
# Ok... Explicando passo a passo:
#
#  1 | Lá em cima 📌Linha 68 ➔ 71, nós criamos as variáveis de listas vazias (que já dá pra perceber como vão funcionar para guardar os dados).
#    
#
#  2 | Depois, pegamos a lista de um produto (ex: combo), colocamos o .append(), e dentro dos parênteses puxamos a nossa variável de 
#    | dados original (data_original) 📌Linha 9, que recebeu todo aquele formato de dicionário (tipo JSON) para organizarmos a mudança.
#
#
#  3 | Usamos o dia que determinamos ali em cima no loop para navegar data por data.
#
#  
#  4 | E por fim, usamos o .get() para buscar o produto específico daquele dia, com o 0 no final funcionando como um porto seguro
#    | caso não tenha tido venda naquele dia!








# ===========================================================================================================================================================
# DEF DE CÁLCULO VARIAÇÃO PERCENTUAL
# ===============================================================================================

# # # # # # # # # # # # # # # # # # # # # # # # # # # #                                          | 
                                                        #                                        | 
def calcular_varicao(hoje, ontem):                      #                                        | Aqui é a parte do cálculo da variação percentual
    if ontem == 0:                                      #                                        | ou seja aqui que faz o cálculo da diferença da 
        return 0.0                                      #                                        | semana passada pra essa semana!
    variacao = ((hoje - ontem) / ontem) * 100           #                                        | 
    return round(variacao, 2)                           #                                        | Nessa primeira linha de Def nós se ontem for 0 ele 
                                                        #                                        | retornar zero justamente para que o primeiro domingo
# Calculando as listas de variação percentual usando o seu loop # # # # # # # # # # # # # #      | esteja em zero para podermos fazer o comparativo
                                                                                            #    | 
combo_var = [0.0]                                                                           #    | E aqui nós fazemos categoria por categoria para que
for i in range (1, len(combo)):                                                             #    | a lista fique bem dinamica
    combo_var.append(calcular_varicao(combo[i], combo[i - 1]))                              #    | 
                                                                                            #    | para iten in domingos comece contando do 1 e leia 
hamburgue_var = [0.0]                                                                       #    | os itens com "combo" 
for i in range(1, len(hamburgue)):                                                          #    | aí ele vai fazer uma lista com os valores que tem vendeu
    hamburgue_var.append(calcular_varicao(hamburgue[i], hamburgue[i - 1]))                  #    | em combo e em baixo ele vai usar  a fórmula do def que eu 
                                                                                            #    | criei e vai pegar a diferença e tranformar em porcentagem
batata_var = [0.0]                                                                          #    | 
for i in range(1, len(batata)):                                                             #    | 
    batata_var.append(calcular_varicao(batata[i], batata[i - 1]))                           #    | 
                                                                                            #    | 
refrigerante_var = [0.0]                                                                    #    | 
for i in range(1, len(refrigerante)):                                                       #    | 
    refrigerante_var.append(calcular_varicao(refrigerante[i], refrigerante[i - 1]))         #    | 
                                                                                            #    | 
# # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      | 









# ===================================================================================================================================================================
# DESIGN DO GRÁFICO COM VALORES 
# ========================================================================================================
                                                                                                          # E por fim a parte visual do código!!!
plt.figure(figsize=(10, 4))                                                                               # É a parte mais simples pois a maioria das
plt.title("Variacao Percentual de Vendas (%)")                                                            # vezes vamos copiar e colar colocoar as variáveis
                                                                                                          # e também alterar o design e a dinamica
# [LINHA GRAFICO DE VARIAÇÃO] # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #      |  
                                                                                                    #    |  
                                                                                                    #    |  plt.plot é o estilo de grafico que é o de linha 
                                                                                                    #    |  data simplificada é a variável da data em formato
                                                                                                    #    |  DD/MM que fizemos lá em cima 📌Linha 24
                                                                                                    #    | 
                                                                                                    #    | Combo_var é a variável do valor em porcentagem
                                                                                                    #    | da variação que fiz anteriormente 📌Linha 104
plt.plot(data_simplificada, combo_var, color="red", marker=".", label="combo %")                    #    |  
plt.plot(data_simplificada, hamburgue_var, color="brown", marker=".", label="hamburgue %")          #    | color é a cor que queremos que a linha do
plt.plot(data_simplificada, batata_var, color="orange", marker=".", label="batata %")               #    |  gráfico tenha;
plt.plot(data_simplificada, refrigerante_var, color="black", marker=".", label="refrigerante %")    #    |                                                                                           
                                                                                                    #    | marker é o que queremos que tenha nas pontas do grafico
                                                                                                    #    | poderia ser um X ou um O mas eu optei por usar um "."
                                                                                                    #    | para ficar mais fácil de ver os valores;
                                                                                                    #    | 
                                                                                                    #    | E o label é o mini grafico onde mostra o que cada linha
                                                                                                    #    | representa 
                                                                                                    #    | 
                                                                                                    #    | 
                                                                                                    #    | 
                                                                                                    #    | 
                                                                                                    #    | 
                                                                                                    #    | 
#[COLOCANDO A % DE VARIAÇÃO EM CIMA DE CADA PONTO "o"] # # # # # # # # # # # # # # # # # # # # # # #     |  
                                                                              #      |                 
for x, y in zip(data_simplificada, combo_var):                                #      | Aqui nessa parte é o código apenas para mostrar os valores calculados em cima              
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='red')       #      | dos pontos para facilitar a visualização dos valores
                                                                              #      |  Usando o combo como exemplo:               
for x, y in zip(data_simplificada, hamburgue_var):                            #      | Em cada volta do loop, a variável x recebe a data (eixo X) e a variável y recebe              
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='brown')     #      | a porcentagem do combo (eixo Y).   
                                                                              #      |              
for x, y in zip(data_simplificada, batata_var):                               #      | aí no plt.text que é um comando de texto a gente coloca:
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='orange')    #      |  x, y + + 1.5, f"{y}%  por que f"{y}%??
                                                                              #      |  Simples! pensa assim se a gente colocasse um combo_var em cada ponto estaria  com 
for x, y in zip(data_simplificada, refrigerante_var):                         #      |  a lista inteira e assim n da pra  fazer nada pois pode bugar todo o nosso gráfico
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='black')     #      |  a partir do momento em que usamos o (data_simplificada, combo_var) a gente criou um
                                                                              #      |  loop tanto pro X quanto pro Y onde o X vai mostrar as datas e o Y  vai mostrar a porcentagem
                                                                              #      | da variação do combo fazendo aparecer de uma em uma vez
                                                                              #      | 
                                                                              #      | FONTSIZE: é o tamanho do texto;
                                                                              #      | 
                                                                              #      | HA: é para qual lado queremos que ele apareça;
                                                                              #      |
                                                                              #      | COLOR: é cor de novo...
                                                                              #      | 
                                                                              #      |   
#[LINHA DIVISÓRIA NO 0%]# # # # # # # # # # # # # # # # # # # # # # # # # # # #      |           
                                                          #      |                                
plt.axhline(0, color="gray", linestyle="--", alpha=0.7)   #      | E por ultimo as configurações de titulos, grades e diviórias!             
plt.xlabel("Domingos")                                    #      | 
plt.ylabel("Variacao (%)")                                #      | PLT.AXHLINE: Cria uma linha horizontal fixada no valor zero do eixo Y;
plt.legend()                                              #      | PLT.XLABEL e YLABEL: Define os textos do eixo X e Y 
plt.grid(True, linestyle="--", alpha=0.5)                 #      | PLT.LEBEND: Aqui é o que ativa o LABEL que é aquele mini grafico com os nomes dos itens
plt.show()                                                #      | PLT.GRID: Grid é o que faz aparecer aquelas grades no gráfico
                                                          #      |
# # # # # # # # # # # # # # # # # # # # # # # # # # # # #        





























                                   ##################
                                 #######################
                                ###     ##################
                                ###     ##################
                                ##########################
                                             #############
                       ###################################   #######
                    ######################################   #########
                   #######################################   ##########
                  #######################################   ############
                  ######################################   ##############
                  ###################################     ###############
                  ###############                      ##################
                   ############   #######################################
                   ###########   #######################################
                    ##########   ######################################
                     #########   #####################################
                       #######   ###################################
                                 #############
                                 ##########################
                                 ##################     ####
                                 ##################     ###
                                  #######################
                                     ##################




                                #############            
                                #################
                                ####          ####                         
                                ####          ####    ####         ####       
                                ####          ####     ####       ####           
                                #################       ####     ####            
                                #############             ####  ####            
                                ####                        ######         
                                ####                         ####           
                                ####                         ####            
                                ####                         ####            
                      ####      ####                         ####    
                      ####      ####                          ###      






                                                            