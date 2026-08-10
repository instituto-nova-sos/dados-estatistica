import csv
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

data_original = {}
data_simplificada = []

# =====================================================================
# 1. LEITURA E PROCESSAMENTO DOS DADOS
# =====================================================================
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

# =====================================================================
# 2. DESIGN PREMIUM COM VERDE NO HAMBÚRGUER
# =====================================================================

plt.style.use("dark_background")
bg_color = "#121212"
grid_color = "#2A2A2A"

colors = {
    "combo": "#FF3366",        # Rosa Neon
    "hamburgue": "#00FFA3",    # Verde Menta Neon
    "batata": "#FFCC00",       # Amarelo Ouro
    "refrigerante": "#00E5FF"  # Ciano Neon
}

fig, ax = plt.subplots(figsize=(14, 7), facecolor=bg_color)
ax.set_facecolor(bg_color)

def plot_premium_lines(x, y, color, label):
    glow = [pe.Stroke(linewidth=5, foreground=color, alpha=0.3), pe.Normal()]
    
    ax.plot(x, y, color=color, linewidth=2.5, marker="o", markersize=8,
            markeredgecolor=bg_color, markeredgewidth=1.5,
            label=label, path_effects=glow)
    
    ax.fill_between(x, y, 0, color=color, alpha=0.05)

plot_premium_lines(data_simplificada, combo_var, colors["combo"], "Combo")
plot_premium_lines(data_simplificada, hamburgue_var, colors["hamburgue"], "Hambúrguer")
plot_premium_lines(data_simplificada, batata_var, colors["batata"], "Batata")
plot_premium_lines(data_simplificada, refrigerante_var, colors["refrigerante"], "Refrigerante")

for i, x_val in enumerate(data_simplificada):
    pontos_do_dia = [
        (combo_var[i], colors["combo"]),
        (hamburgue_var[i], colors["hamburgue"]),
        (batata_var[i], colors["batata"]),
        (refrigerante_var[i], colors["refrigerante"])
    ]
    
    pontos_do_dia.sort(key=lambda p: p[0])
    
    offsets = [
        (-30, -35), 
        (-10, -15), 
        ( 10,  15), 
        ( 30,  35)  
    ]
    
    for (y_val, color), (off_x, off_y) in zip(pontos_do_dia, offsets):
        ax.annotate(
            f"{y_val}%",
            xy=(x_val, y_val),
            xytext=(off_x, off_y),
            textcoords="offset points",
            ha='center', va='center',
            color=color, fontweight='bold', fontsize=9,
            bbox=dict(facecolor=bg_color, edgecolor=color, alpha=0.8, boxstyle='round,pad=0.3', linewidth=0.8),
            arrowprops=dict(arrowstyle="-", color=color, alpha=0.6, linewidth=1)
        )

ax.axhline(0, color="#FFFFFF", linestyle="-", linewidth=1.5, alpha=0.3, zorder=0)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color(grid_color)
ax.spines["bottom"].set_color(grid_color)
ax.tick_params(axis="both", colors="#A0A0A0", labelsize=10)
ax.grid(axis='y', color=grid_color, linestyle='--', linewidth=0.7, alpha=0.7)

ax.margins(x=0.10, y=0.15)

plt.title("Variação Percentual de Vendas", fontsize=18, color="#FFFFFF", fontweight="bold", pad=20, loc="left")
plt.xlabel("Dias de Venda", fontsize=11, color="#A0A0A0", labelpad=15)
plt.ylabel("Variação (%)", fontsize=11, color="#A0A0A0", labelpad=10)

leg = ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=4, 
                frameon=False, fontsize=11, labelcolor="#E0E0E0")

plt.tight_layout()
plt.show()