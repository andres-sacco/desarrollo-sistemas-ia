"""Copia el código de las diapositivas de cada semana a ../laboratorios/semanaNN/ para correrlo y probarlo.

Toma las diapositivas de la presentación de cada semana, tal como las arma cursada.py, así el laboratorio
tiene exactamente el código que se muestra en clase. Las semanas que juntan dos módulos quedan en una sola
carpeta. Cada diapositiva de tipo `codigo` va al archivo que indica su `archivo`:
- "x.py (continuación)" y "x.py (agregado)" se agregan al final de x.py;
- los rótulos que no son archivos (Terminal, Consultas, Dockerfile y terminal) van a comandos.txt.

Después copia los archivos de apoyo que no están en las diapositivas (apoyo/semanaNN/), como el script que
entrena el modelo de la API. apoyo/README.md y apoyo/requirements.txt van a la raíz de ../laboratorios.

Uso: python extraer_laboratorios.py
"""
import glob
import os
import re
import shutil

from cursada import SEMANAS

BASE = os.path.dirname(os.path.abspath(__file__))
DESTINO = os.path.join(os.path.dirname(BASE), "laboratorios")
NO_ARCHIVOS = {"Terminal", "Consultas", "Dockerfile y terminal"}


def main():
    if os.path.isdir(DESTINO):
        for carpeta in glob.glob(os.path.join(DESTINO, "s[0-9][0-9]")) + glob.glob(os.path.join(DESTINO, "semana[0-9][0-9]")):
            shutil.rmtree(carpeta)
    for numero, armar in SEMANAS.items():
        _, diapositivas = armar()
        semana = f"semana{numero:02d}"
        archivos = {}
        for d in diapositivas:
            if d["tipo"] != "codigo":
                continue
            rotulo = d["archivo"]
            if rotulo in NO_ARCHIVOS:
                nombre = "comandos.txt"
                texto = f"# {d['titulo']}\n{d['codigo']}\n"
            else:
                nombre = re.sub(r"\s*\((continuación|agregado)\)$", "", rotulo)
                texto = d["codigo"] + "\n"
                if "(agregado)" in rotulo and nombre not in archivos:
                    raise ValueError(f"{semana}: {rotulo} se agrega a un archivo que la semana no tiene")
            archivos[nombre] = archivos.get(nombre, "") + ("\n" if nombre in archivos else "") + texto
        for nombre, texto in archivos.items():
            salida = os.path.join(DESTINO, semana, nombre)
            os.makedirs(os.path.dirname(salida), exist_ok=True)
            with open(salida, "w", encoding="utf-8") as f:
                f.write(texto)
            print(f"{semana}/{nombre}")
    apoyo = os.path.join(BASE, "apoyo")
    for origen in glob.glob(os.path.join(apoyo, "**", "*"), recursive=True):
        if os.path.isfile(origen):
            relativo = os.path.relpath(origen, apoyo)
            os.makedirs(os.path.dirname(os.path.join(DESTINO, relativo)), exist_ok=True)
            shutil.copy(origen, os.path.join(DESTINO, relativo))
            print(f"{relativo} (apoyo)")


if __name__ == "__main__":
    main()
