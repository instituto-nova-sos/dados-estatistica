import csv
import matplotlib.pyplot as plt
import statistics

# Dicionário ou listas para agrupar por data

data_original = {}
data_simplificada = []

with open(file='matplotlib_nicolas/food_truck.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        data = linha["date"]
        data_formatada = f"{data[8:10]}/{data[5:7]}" #👀
        
        if data_formatada not in data_simplificada:
            data_simplificada.append(data_formatada)
            
        if data_formatada not in data_original:
            data_original[data_formatada] = {}






            
        produto = linha["product"]
        quantidade = int(linha['quantity'])
        preco_unitario = float(linha['unit_price'])
        categoria = None



        if "combo" in produto:
            categoria = "combo"
        elif "hamburguer" in produto:
            categoria = "hamburgue"
        elif "batata" in produto:
            categoria = "batata"
        elif "refrigerante" in produto:
            categoria = "refrigerante"

    
        if categoria:
            data_original[data_formatada][categoria] = {
                "quantidade": quantidade,
                "preco_unitario": preco_unitario
            }









# Separando em listas individuais perfeitamente alinhadas com os domingos únicos
combo = []
hamburguer = []
batata = []
refrigerante = []

for dia in data_simplificada:
    combo.append(data_original[dia].get("combo", {}).get("quantidade", 0))
    hamburguer.append(data_original[dia].get("hamburgue", {}).get("quantidade", 0))
    batata.append(data_original[dia].get("batata", {}).get("quantidade", 0))
    refrigerante.append(data_original[dia].get("refrigerante", {}).get("quantidade", 0))


# Calculando o faturamento total em R$
combo_reais = []
hamburguer_reais = []
batata_reais = []
refrigerante_reais = []

for dia in data_simplificada:
    c = data_original[dia].get("combo", {})
    h = data_original[dia].get("hamburgue", {})
    b = data_original[dia].get("batata", {})
    r = data_original[dia].get("refrigerante", {})

    combo_reais.append(c.get("quantidade", 0) * c.get("preco_unitario", 0))
    hamburguer_reais.append(h.get("quantidade", 0) * h.get("preco_unitario", 0))
    batata_reais.append(b.get("quantidade", 0) * b.get("preco_unitario", 0))
    refrigerante_reais.append(r.get("quantidade", 0) * r.get("preco_unitario", 0))




    
plt.title("Tendencia de Vendas por Domingo")

# Linhas para mostrar a tendência
plt.plot(data_simplificada, combo, color="red", linestyle="-", marker=".", label="combo")
plt.plot(data_simplificada, hamburguer, color="brown", linestyle="-", marker=".", label="hamburguer")
plt.plot(data_simplificada, batata, color="orange", linestyle="-", marker=".", label="batata")
plt.plot(data_simplificada, refrigerante, color="green", linestyle="-", marker=".", label="refrigerante")






for x, y, y_rs in zip(data_simplificada, combo, combo_reais):
    plt.text(x, y + 1.0, f"R${y_rs:.2f}", fontsize=8, ha='center', color='red')

for x, y, y_rs in zip(data_simplificada, hamburguer, hamburguer_reais):
    plt.text(x, y + 1.0, f"R${y_rs:.2f}", fontsize=8, ha='center', color='brown')

for x, y, y_rs in zip(data_simplificada, batata, batata_reais):
    plt.text(x, y + 1.0, f"R${y_rs:.2f}", fontsize=8, ha='center', color='orange')

for x, y, y_rs in zip(data_simplificada, refrigerante, refrigerante_reais):
    plt.text(x, y + 1.0, f"R${y_rs:.2f}", fontsize=8, ha='center', color='green')

plt.xlabel("Domingos")
plt.ylabel("Quantidade Vendida")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.show()






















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
                                 ##################     ###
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


                    