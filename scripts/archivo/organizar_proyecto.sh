#!/data/data/com.termux/files/usr/bin/bash

# Define la carpeta principal del proyecto
PROYECTO="/storage/emulated/0/PruebaConstructor/8PuzzleIA"

# Define la carpeta de descargas
DESCARGAS="/storage/emulated/0/Download"

# Comprueba que el proyecto exista
if [ ! -d "$PROYECTO" ]; then
    echo "No se encuentra la carpeta del proyecto"
    exit 1
fi

# Crea las carpetas de organización
mkdir -p "$PROYECTO/1_Informe"
mkdir -p "$PROYECTO/2_Resultados"
mkdir -p "$PROYECTO/3_Algoritmos"
mkdir -p "$PROYECTO/4_Interfaz"
mkdir -p "$PROYECTO/5_Documentacion"

echo "C

