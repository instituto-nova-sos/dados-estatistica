import csv
import matplotlib.pyplot as plt

data_original = {}
data_simplificada = []

with open(file='MATPLOTLIB_NICOLAS/food_truck.csv', newline="", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)




    
    for linha in leitor:
        data = linha["date"]

        data_formatada = f"{data[8:10]}/{data[5:7]}"


        if data_formatada not in data_simplificada:
            data_simplificada.append(data_formatada)


        if data_formatada not in data_original:
            data_original[data_formatada] = {
                "combo": 0,
                "hamburgue": 0,
                "batata": 0,
                "refrigerante": 0,
            }

        produto = linha["product"].lower()
        quantidade = int(linha["quantity"])

        # Soma a quantidade em vez de apenas substituir (=)
        if "combo" in produto:
            data_original[data_formatada]["combo"] += quantidade
        elif "hamburguer" in produto or "hamburgue" in produto:
            data_original[data_formatada]["hamburgue"] += quantidade
        elif "batata" in produto:
            data_original[data_formatada]["batata"] += quantidade
        elif "refrigerante" in produto or "refri" in produto:
            data_original[data_formatada]["refrigerante"] += quantidade



combo = []
hamburgue = []
batata = []
refrigerante = []

for dia in data_simplificada:
    combo.append(data_original[dia].get("combo", 0))
    hamburgue.append(data_original[dia].get("hamburgue", 0))
    batata.append(data_original[dia].get("batata", 0))
    refrigerante.append(data_original[dia].get("refrigerante", 0))






def calcular_varicao(hoje, ontem):
    if ontem == 0:
        return 0.0
    variacao = ((hoje - ontem) / ontem) * 100
    return round(variacao, 2)

combo_var = [0.0]
for i in range(1, len(combo)):
    combo_var.append(calcular_varicao(combo[i], combo[i - 1]))

hamburgue_var = [0.0]
for i in range(1, len(hamburgue)):
    hamburgue_var.append(calcular_varicao(hamburgue[i], hamburgue[i - 1]))

batata_var = [0.0]
for i in range(1, len(batata)):
    batata_var.append(calcular_varicao(batata[i], batata[i - 1]))

refrigerante_var = [0.0]
for i in range(1, len(refrigerante)):
    refrigerante_var.append(calcular_varicao(refrigerante[i], refrigerante[i - 1]))







plt.figure(figsize=(10, 4))
plt.title("Variacao Percentual de Vendas (%)")

plt.plot(data_simplificada, combo_var, color="red", marker=".", label="combo %")
plt.plot(data_simplificada, hamburgue_var, color="brown", marker=".", label="hamburgue %")
plt.plot(data_simplificada, batata_var, color="orange", marker=".", label="batata %")
plt.plot(data_simplificada, refrigerante_var, color="black", marker=".", label="refrigerante %")

for x, y in zip(data_simplificada, combo_var):
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='red')

for x, y in zip(data_simplificada, hamburgue_var):
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='brown')

for x, y in zip(data_simplificada, batata_var):
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='orange')

for x, y in zip(data_simplificada, refrigerante_var):
    plt.text(x, y + 1.5, f"{y}%", fontsize=8, ha='center', color='black')





    

plt.axhline(0, color="gray", linestyle="--", alpha=0.7)
plt.xlabel("Domingos")
plt.ylabel("Variacao (%)")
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