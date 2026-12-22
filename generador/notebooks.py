"""Genera los notebooks de cada semana de la cursada a partir de generador/cuadernos/sNN.py.

Las fuentes conservan el número de módulo (sNN), como los laboratorios y el contenido de las diapositivas.
cursada.MODULO_A_SEMANA dice en qué semana se usa cada módulo. Las semanas 1, 5, 6 y 12 juntan dos módulos:
su notebook tiene dos partes, con el título de la presentación de esa semana.

Cada semana con notebook produce tres archivos en ../notebooks/:
- demos/semanaNN_demo.ipynb: demostración para que el docente la corra en vivo durante la teoría;
- guias/semanaNN_guia.ipynb: guía del laboratorio para el estudiante, con ejercicios para completar;
- guias_resueltas/semanaNN_guia_resuelta.ipynb: la misma guía con las soluciones, solo para docentes.

Uso:
    python notebooks.py                 # genera todas las semanas
    python notebooks.py 5 6             # solo las semanas 5 y 6
    python notebooks.py --ejecutar      # además ejecuta las demos y las guías resueltas y guarda sus salidas

Formato de generador/cuadernos/sNN.py:

    TITULO = "Representación del conocimiento"
    DEMO = [celda, ...]
    GUIA = [celda, ...]

Cada celda es una de estas:
    ("md", "texto en Markdown")
    ("code", "código que aparece igual en todas las versiones")
    ("ejercicio", {"consigna": "Markdown", "inicio": "código con ... para completar",
                   "solucion": "código completo", "comprobacion": "asserts opcionales"})

En la guía del estudiante, un ejercicio muestra la consigna, el código de inicio y la comprobación.
En la guía resuelta, muestra la consigna, la solución y la comprobación. Los ejercicios se numeran
dentro de cada parte, así las referencias del texto ("el ejercicio 5") siguen valiendo.
"""
import importlib.util
import os
import sys

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

BASE = os.path.dirname(os.path.abspath(__file__))
DESTINO = os.path.join(os.path.dirname(BASE), "notebooks")
CARPETAS = {"demo": "demos", "guia": "guias", "resuelta": "guias_resueltas"}
SUFIJOS = {"demo": "demo", "guia": "guia", "resuelta": "guia_resuelta"}
ENCABEZADO = {
    "demo": "Demostración para la clase teórica. Corré las celdas en orden y comentá cada resultado.",
    "guia": "Guía del laboratorio. Completá las celdas marcadas con `...` y corré la comprobación de cada ejercicio.",
    "resuelta": "Guía del laboratorio **resuelta**. Es solo para docentes: no la publiques.",
}


def semanas_con_notebook():
    """{semana: [módulos con cuaderno, en orden]}."""
    from cursada import MODULO_A_SEMANA
    semanas = {}
    for mod, n in sorted(MODULO_A_SEMANA.items()):
        if os.path.exists(os.path.join(BASE, "cuadernos", mod + ".py")):
            semanas.setdefault(n, []).append(mod)
    return dict(sorted(semanas.items()))


def titulo_semana(semana, cuadernos):
    """Una sola parte: el título del cuaderno. Dos partes: el de la portada de la presentación de la semana."""
    if len(cuadernos) == 1:
        return cuadernos[0].TITULO
    from cursada import SEMANAS
    _, diapositivas = SEMANAS[semana]()
    return diapositivas[0]["titulo"]


def cargar(ruta):
    spec = importlib.util.spec_from_file_location("cuaderno", ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def agregar_celdas(nb, nombre, celdas, version):
    n_ejercicio = 0
    for celda in celdas:
        tipo = celda[0]
        if tipo == "md":
            nb.cells.append(new_markdown_cell(celda[1].strip()))
        elif tipo == "code":
            nb.cells.append(new_code_cell(celda[1].strip()))
        elif tipo == "ejercicio":
            e = celda[1]
            n_ejercicio += 1
            nb.cells.append(new_markdown_cell(f"### Ejercicio {n_ejercicio}\n\n{e['consigna'].strip()}"))
            codigo = e["inicio"] if version == "guia" else e["solucion"]
            nb.cells.append(new_code_cell(codigo.strip()))
            if e.get("comprobacion"):
                nb.cells.append(new_code_cell("# Comprobación: si no da error, el ejercicio está bien\n"
                                              + e["comprobacion"].strip()))
        else:
            raise ValueError(f"{nombre}: tipo de celda desconocido {tipo!r}")


def armar(semana, titulo, partes, version):
    """partes: [(nombre del módulo, módulo cargado)]."""
    nb = new_notebook()
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nb.metadata["language_info"] = {"name": "python"}
    nb.cells.append(new_markdown_cell(
        f"# Semana {semana}: {titulo}\n\n**Desarrollo de sistemas de IA** · {ENCABEZADO[version]}"))
    if len(partes) > 1:
        nb.cells[0].source += "\n\n" + "\n".join(
            f"{k}. Parte {k}: {m.TITULO}" for k, (_, m) in enumerate(partes, 1))
    for k, (nombre, mod) in enumerate(partes, 1):
        if len(partes) > 1:
            nb.cells.append(new_markdown_cell(f"# Parte {k}: {mod.TITULO}"))
        agregar_celdas(nb, nombre, mod.DEMO if version == "demo" else mod.GUIA, version)
    return nb


def ejecutar(nb):
    """Ejecuta en una carpeta temporal, para que los archivos que crea el notebook no queden en el repositorio."""
    import tempfile
    from nbclient import NotebookClient
    with tempfile.TemporaryDirectory() as tmp:
        NotebookClient(nb, timeout=600, kernel_name="python3",
                       resources={"metadata": {"path": tmp}}).execute()


def main(argv):
    ejecutar_nb = "--ejecutar" in argv
    pedidas = {int(a) for a in argv if a.isdigit()}
    fallas = 0
    for semana, nombres in semanas_con_notebook().items():
        if pedidas and semana not in pedidas:
            continue
        partes = [(n, cargar(os.path.join(BASE, "cuadernos", n + ".py"))) for n in nombres]
        titulo = titulo_semana(semana, [m for _, m in partes])
        for version in ("demo", "guia", "resuelta"):
            nb = armar(semana, titulo, partes, version)
            carpeta = os.path.join(DESTINO, CARPETAS[version])
            os.makedirs(carpeta, exist_ok=True)
            salida = os.path.join(carpeta, f"semana{semana:02d}_{SUFIJOS[version]}.ipynb")
            estado = "OK"
            if ejecutar_nb and version != "guia":
                try:
                    ejecutar(nb)
                except Exception as error:  # se informa y se sigue con las demás
                    estado = f"FALLA: {str(error).strip().splitlines()[-1][:200]}"
                    fallas += 1
            nbformat.write(nb, salida)
            print(f"{estado} {os.path.relpath(salida, DESTINO)}")
    if ejecutar_nb:
        print(f"\n{fallas} fallas")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
