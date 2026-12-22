"""Corre el código de ../laboratorios en una copia temporal y avisa qué falla.

Conviene correrlo antes de cada cuatrimestre, con el entorno de ../laboratorios/requirements.txt,
porque las librerías cambian sus APIs. Uso: python probar_laboratorios.py
"""
import os
import shutil
import subprocess
import sys
import tempfile

LABS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "laboratorios")
# (carpeta, comandos que se corren en orden); los de la semana 10 comparten variables
PRUEBAS = [
    ("semana01", ["metricas_negocio.py", "metricas_tecnicas.py"]),
    ("semana02", ["motor_reglas.py"]),
    ("semana03", ["red_conecta.py", "muestreo.py"]),
    ("semana04", ["asistente.py"]),
    ("semana05/src", ["pipeline.py", "fuga.py", "experimentos.py"]),
    ("semana06", ["entrenar.py", "monitoreo/psi.py", "-m pytest -q"]),
    ("semana08", ["umbral.py", "decision.py", "asignacion.py"]),
    ("semana09", ["q_learning.py", "explicar.py"]),
    ("semana10", ["todo_semana10"]),
    ("semana11", ["equidad.py", "recall.py"]),
    ("semana12", ["deriva.py", "lazo.py"]),
]


def main():
    entorno = dict(os.environ, MPLBACKEND="Agg", PYTHONWARNINGS="ignore")
    entorno.pop("LLM_URL", None)
    fallas = 0
    with tempfile.TemporaryDirectory() as tmp:
        copia = os.path.join(tmp, "labs")
        shutil.copytree(LABS, copia)
        s10 = os.path.join(copia, "semana10")
        with open(os.path.join(s10, "todo_semana10"), "w", encoding="utf-8") as f:
            for parte in ("1_curvas.py", "2_calibracion.py", "3_validacion.py"):
                f.write(open(os.path.join(s10, parte), encoding="utf-8").read() + "\n")
        for carpeta, comandos in PRUEBAS:
            for cmd in comandos:
                args = [sys.executable] + cmd.split()
                r = subprocess.run(args, cwd=os.path.join(copia, carpeta), env=entorno,
                                   capture_output=True, text=True, timeout=900)
                estado = "OK " if r.returncode == 0 else "FALLA"
                fallas += r.returncode != 0
                print(f"{estado} {carpeta}/{cmd}")
                if r.returncode:
                    print("    " + "\n    ".join(r.stderr.strip().splitlines()[-5:]))
    print(f"\n{fallas} fallas")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
