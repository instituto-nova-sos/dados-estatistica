import csv
import matplotlib.pyplot as plt

# ==========================================================
# 1. PROCESSAMENTO DE DADOS (Mantido e Otimizado)
# ==========================================================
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
            data_original[data_formatada] = {}
            
        produto = linha["product"]
        quantidade = int(linha['quantity'])
        
        if "combo" in produto:
            data_original[data_formatada]["combo"] = quantidade
        elif "hamburguer" in produto or "hamburgue" in produto:
            data_original[data_formatada]["hamburgue"] = quantidade
        elif "batata" in produto:
            data_original[data_formatada]["batata"] = quantidade
        elif "refrigerante" in produto or "refri" in produto:
            data_original[data_formatada]["refrigerante"] = quantidade

combo, hamburgue, batata, refrigerante = [], [], [], []

for dia in data_simplificada:
    combo.append(data_original[dia].get("combo", 0))
    hamburgue.append(data_original[dia].get("hamburgue", 0))
    batata.append(data_original[dia].get("batata", 0))
    refrigerante.append(data_original[dia].get("refrigerante", 0))






























# ==========================================
# 2. DESIGN SYSTEM & ESTILIZAÇÃO PROFISSIONAL
# ==========================================
# Configuração da paleta de cores (Estilo Dashboard Moderna)
CORES = {
    "fundo": "#121214",       # Preto carvão ultra-moderno (Spotify/Discord style)
    "card": "#1e1e24",        # Cinza escuro para elementos
    "combo": "#FF5964",       # Coral vibrante (Destaque principal)
    "hamburgue": "#FF924C",   # Laranja quente
    "batata": "#FFCA3A",      # Amarelo batata/ouro
    "refrigerante": "#8AC926" # Verde menta/refrescante
}

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 5.5), facecolor=CORES["fundo"])
ax.set_facecolor(CORES["card"])

# Removendo bordas desnecessárias (Spines) para um visual "Clean"
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#444444')
ax.spines['bottom'].set_color('#444444')

# ==========================================
# 3. PLOTAGEM COM LINHAS SUAVES E MARCADORES
# ==========================================
# Usando linewidth mais grosso e marcadores elegantes
plt.plot(data_simplificada, combo, color=CORES["combo"], linestyle="-", linewidth=2.5, marker="o", markersize=6, label="Combo")
plt.plot(data_simplificada, hamburgue, color=CORES["hamburgue"], linestyle="-", linewidth=2, marker="s", markersize=5, label="Hambúrguer")
plt.plot(data_simplificada, batata, color=CORES["batata"], linestyle="-", linewidth=2, marker="^", markersize=5, label="Batata")
plt.plot(data_simplificada, refrigerante, color=CORES["refrigerante"], linestyle="-", linewidth=2, marker="d", markersize=5, label="Refrigerante")

# ==========================================
# 4. TIPOGRAFIA E RÓTULOS INTELIGENTES
# ==========================================
plt.title("Tendência de Vendas por Domingo", fontsize=14, fontweight='bold', color='white', pad=20, loc='left')
plt.xlabel("Datas (Domingos)", fontsize=10, color='#aaaaaa', labelpad=10)
plt.ylabel("Quantidade Vendida", fontsize=10, color='#aaaaaa', labelpad=10)

# Deixando os ticks (eixos) mais discretos
plt.xticks(fontsize=9, color='#cccccc', rotation=30)
plt.yticks(fontsize=9, color='#cccccc')

# Grid sutil apenas no eixo Y para não poluir
ax.yaxis.grid(True, linestyle="--", alpha=0.15, color='white')
ax.xaxis.grid(False)

# Legenda flutuante limpa e sem caixa pesada
plt.legend(frameon=True, facecolor=CORES["card"], edgecolor='none', fontsize=9, labelcolor='white', loc='upper left')

# Ajusta o layout automaticamente para evitar cortes
plt.tight_layout()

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