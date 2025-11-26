import numpy as np
from scipy.optimize import curve_fit
from matplotlib import pyplot as plt
import pandas as pd
import seaborn as sns

# Supervivencia celular vs dosis
def sup_cell_vs_dosis(x, Smax, Smin, IC50,n):
    return ((Smin) + ((Smax-Smin)/(1+(x/IC50)**n)))

file = 'ANOVA_input.txt'
df = pd.read_csv(file,sep='\t')


# Filtro de condiciones experimentales
df_sel = df[
    (df['cell_line'] == 'MCF7') &
    (df['agent'] == 'bortezomib') &
    (df['treatment_time'] == '24h') &
    (df['seeding_density'] == 7500) &
    (df['resazurin_concentration'] == '10%') &
    (df['antibiotics'] == 'no')
]

# Agrupar por dosis y calcular promedio de viabilidad
grouped = df_sel.groupby('dose')['cell_viability'].mean().reset_index()

# Definir x (dosis) e y (viabilidad)
x = grouped['dose'].values.astype(float)
y = grouped['cell_viability'].values.astype(float)

# Fit the model to the data
param, param_cov = curve_fit(sup_cell_vs_dosis, x, y)

# Evaluar la curva ajustada
x_fit = np.linspace(min(x), max(x), 1000)
y_fit = sup_cell_vs_dosis(x_fit, *param)

# Graficar
plt.figure(figsize=(8,5))
sns.scatterplot(x=x, y=y, label='Datos experimentales', color='#0091AB',s=50)
plt.plot(x_fit, y_fit, color='#00D6FC', label='Ajuste de la formula',linewidth=3)
plt.xscale('log')
plt.xlabel('Dosis [nM]',fontsize=14)
plt.ylabel('Supervivencia célular [%]',fontsize=14)
plt.ylim(0, 110)
plt.title('Supervivencia célular de MCF7 tratada \n' 'con Bortezomib durante 24h',fontsize=14)
plt.legend(loc='center right', fontsize=12)
plt.grid(False)
sns.despine(top=True, right=True)

# Mostrar valores ajustados en la gráfica
textstr = (
    'Parámetros ajustados:\n'
    f"Smax = {param[0]:.2f} %\n"
    f"Smin = {param[1]:.2f} %\n"
    f"IC₅₀ = {param[2]:.2f} nM\n"
    f"n     = {param[3]:.2f}"
)
plt.text(0.05, 0.1, textstr, transform=plt.gca().transAxes,
         fontsize=12, bbox=dict(facecolor='white', alpha=0.8))

plt.savefig("curve_fitting3.png",
            dpi=300,
            bbox_inches='tight',
            transparent=True)
plt.show()

print(f"Parámetros ajustados:\nSmax = {param[0]:.2f}, Smin = {param[1]:.2f}, IC50 = {param[2]:.2f}, n = {param[3]:.2f}")
