#!/data/data/com.termux/files/usr/bin/bash

# Define las rutas principales
PROYECTO="/storage/emulated/0/PruebaConstructor/8PuzzleIA"
DESCARGAS="/storage/emulated/0/Download"

# Crea las carpetas de organización
mkdir -p "$PROYECTO/1_Informe"
mkdir -p "$PROYECTO/2_Resultados"
mkdir -p "$PROYECTO/3_Algoritmos"
mkdir -p "$PROYECTO/4_Interfaz"
mkdir -p "$PROYECTO/5_Documentacion"

# Copia el informe Word
if [ -f "$DESCARGAS/Informe_Final_8Puzzle_Definitivo.docx" ]; then
    cp -n "$DESCARGAS/Informe_Final_8Puzzle_Definitivo.docx" "$PROYECTO/1_Informe/"
    echo "Informe Word copiado"
else
    echo "No se encontró el informe Word"
fi

# Copia el informe PDF
if [ -f "$DESCARGAS/Informe_Final_8Puzzle_Definitivo.pdf" ]; then
    cp -n "$DESCARGAS/Informe_Final_8Puzzle_Definitivo.pdf" "$PROYECTO/1_Informe/"
    echo "Informe PDF copiado"
else
    echo "No se encontró el informe PDF"
fi

# Copia los resultados experimentales
if [ -d "$PROYECTO/resultados" ]; then
    cp -n "$PROYECTO"/resultados/*.csv "$PROYECTO/2_Resultados/" 2>/dev/null
    echo "Resultados CSV copiados si estaban disponibles"
fi

# Informa que la organización inicial terminó
echo "Organización inicial completada"
