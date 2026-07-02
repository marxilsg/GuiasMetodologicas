import yt_dlp
import whisper
import pandas as pd
from yt_dlp import YoutubeDL
import torch
import os
from pathlib import Path
import random
import time
import sys

archivo = sys.argv[1]
name = archivo.replace("urls_tiktok_", "").replace(".csv", "")
print(name)

module_path=os.path.join(
    Path.home(), "ruta_archivos", archivo
)

df= pd.read_csv(module_path)

print(df)

urls = df["url"]

data = []
fallidas = []

for url in urls:
    try:
        ydl_opts = {}
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
        
            # Extraer los campos
            video_info = {
                "id": info.get("id"),
                "title": info.get("title"),
                "uploader": info.get("uploader"),
                "upload_date": info.get("upload_date"),
                "duration": info.get("duration"),
                "view_count": info.get("view_count"),
                "like_count": info.get("like_count"),
                "comment_count": info.get("comment_count"),
                "description": info.get("description"),
                "tags": info.get("tags"),
                "webpage_url": info.get("webpage_url"),
                "track": info.get("track"),
                "repost_count":info.get("repost_count", "No disponible")
            }
            data.append(video_info)
        numero = random.uniform(30, 40)  
        print(numero)
        time.sleep(numero)
    except Exception as e:
        print(f"Error al procesar {url}: {e}")
        fallidas.append({"url": url}) 
        numero = random.uniform(30, 40) 
        print(numero)
        time.sleep(numero)
        continue

df_end = pd.DataFrame(data)

df_fallidos = pd.DataFrame(fallidas)

print("Echas")
print(df_end)
print("Fallidas")
print(df_fallidos)

df_end.to_csv(f"data_{name}.csv", index=False)
df_fallidos.to_csv(f"fallidos_{name}.csv", index=False)

