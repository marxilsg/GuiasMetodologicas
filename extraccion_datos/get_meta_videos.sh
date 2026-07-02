#!/bin/bash

# Buscar todos los archivos .csv en la carpeta
for archivo in *.csv; do
    # Verificar que existan archivos antes de ejecutar
    if [ -f "$archivo" ]; then
        echo "Procesando $archivo..."
        python3 get_meta_videos.py "$archivo"
    fi
done