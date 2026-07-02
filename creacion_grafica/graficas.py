import pandas as pd
import numpy as np
import json
import re
import os
from pathlib import Path
import sys
import ast
import matplotlib.pyplot as plt
import math
import seaborn as sns
from datetime import datetime, timedelta

archivo = "datos_grafica.csv"

# ========= LEER DATAFRAME ================== #

module_path=os.path.join(
    Path.home(), "ruta/archivo",archivo
)

df= pd.read_csv(module_path)

print(df)

archivo = "candidatos_genero.csv"

# ========= LEER DATAFRAME ================== #

module_path=os.path.join(
    Path.home(), "ruta_archivo",archivo
)

df_1= pd.read_csv(module_path)

print(df_1)

df_1 = df_1.rename(columns={"user": "canal"})
print(df_1.columns)

df_1 = df_1[["canal", "genero", "url"]]

# ====== UNIR Y ELEGIR COLUMANAS PARA GRAFICAR === #

df_all = pd.merge(df, df_1, on="canal", how="inner")

print(df_all.columns)

df_all = df_all[["canal", "seguidores", "genero",
                 "grupo_seguidores", "RFM_score" ]]

print(df_all)

df_all["grupo_seguidores"] = df_all["grupo_seguidores"].str.replace("–", "-", regex=False)

print(df_all["grupo_seguidores"].unique())

orden_grupos = ["23-266", "266-615", "615-1415", "1415-5133", "5133-91300"]
# Convertir la columna a categoría ordenada
df_all["grupo_seguidores"] = pd.Categorical(df_all["grupo_seguidores"], 
                                              categories=orden_grupos, 
                                              ordered=True)

# Ordenar por grupo, género y RFM score descendente
df_all = df_all.sort_values(["grupo_seguidores", "genero"], ascending=[False, True])
print(df_all)

# Tomar los top 2 por grupo y género
#df_all = df_all.groupby(["grupo_seguidores", "genero"]).head(4).reset_index(drop=True)
#print(df_all)

filtro_1 = df_all["RFM_score"] > 500
filtro_2 = df_all["RFM_score"] < 600

df_all = df_all[filtro_1 & filtro_2]

print(df_all)
print(df_all["RFM_score"].unique())

# Gráfica con un subgráfico por canal
g = sns.catplot(
    data=df_all,
    x="RFM_score", 
    y="canal",         
    hue="genero",          
    col="grupo_seguidores",          
    kind="bar",
    col_wrap=3,            
    height=4,              
    aspect=1.2,             
    legend=True
)

g.set_axis_labels("RFM Score", "Grupo de seguidores")
g.set_titles("Grupo seguidores: {col_name}")
g._legend.set_bbox_to_anchor((1, 0.5)) 
g._legend.set_loc('center left') 

ticks = df_all["RFM_score"].unique()
plt.xticks(ticks)
for ax in g.axes.flatten():
    ax.grid(True, linestyle='--', color='gray', linewidth=0.7)
    plt.setp(ax.get_xticklabels(), rotation=90)  
plt.xlim(530, 555)
plt.tight_layout()
plt.savefig("grafica_rfm.png", dpi=300, bbox_inches='tight') 
plt.savefig(f'grafica_rfm.svg', format='svg') 




