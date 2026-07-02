# Código para la obtención de metadatos de cada video

get_meta_videos.py: Este script utiliza la biblioteca yt_dlp de Python para acceder a cada URL del archivo urls_nombre_canal.csv y extraer metadatos como: número de vistas, likes, comentarios, reposts, descripción del video, entre otros. Los resultados se almacenan en un archivo denominado meta_videos_nombre_canal.csv.


get_meta_videos.sh: Este script procesa todos los archivos, con urls de distintos canales, de la carpeta y, para cada uno, ejecuta get_meta_videos.py, recopilando los metadatos de todas las URLs contenidas en su correspondiente archivo.

Ejecución en terminal
Para ejecutar el programa, utilice el siguiente comando en la terminal:
source get_meta_videos.sh



