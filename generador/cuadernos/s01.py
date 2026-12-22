TITULO = "Sistemas inteligentes, agentes y ciclo de vida"

DEMO = [
    ("md", """
## 1. Tres agentes frente al mismo problema

Conecta tiene un solo técnico de guardia para tres zonas. Cada hora, una zona puede tener una falla de red que nadie ve directamente: lo único que el agente percibe son los reclamos que llegan, y los reclamos tienen ruido (algunos clientes reclaman sin que haya falla). El entorno es **parcialmente observable** y **estocástico**.

Comparamos tres agentes:

- **Reactivo simple**: manda al técnico a la zona con más reclamos en la última hora.
- **Basado en modelo**: acumula los reclamos de las últimas horas en un estado interno y decide con ese estado.
- **Basado en utilidad**: usa el mismo estado, pero pondera por la cantidad de clientes de cada zona.

La medida de desempeño es la cantidad de horas-cliente sin servicio: menos es mejor.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

CLIENTES = np.array([5000, 2000, 800])        # clientes por zona: centro, norte, rural
P_FALLA = 0.04                                 # probabilidad de que empiece una falla por hora y zona

def simular(agente, horas=2000, semilla=0):
    rng = np.random.default_rng(semilla)
    falla = np.zeros(3, dtype=bool)
    estado = np.zeros(3)                       # memoria del agente (si la usa)
    sin_servicio = 0.0
    for _ in range(horas):
        falla |= rng.random(3) < P_FALLA       # empiezan fallas nuevas
        tasa = np.where(falla, 0.004, 0.0004) * CLIENTES
        reclamos = rng.poisson(tasa)           # lo único que el agente percibe
        zona, estado = agente(reclamos, estado)
        falla[zona] = False                    # el técnico repara la zona que visita
        sin_servicio += (falla * CLIENTES).sum()
    return sin_servicio / 1e3

def reactivo(reclamos, estado):
    return int(np.argmax(reclamos)), estado

def basado_en_modelo(reclamos, estado):
    estado = 0.6 * estado + reclamos          # recuerda lo que vio, con olvido
    zona = int(np.argmax(estado / CLIENTES))   # reclamos por cliente: señal de falla
    estado[zona] = 0                           # después de la visita, empieza de cero
    return zona, estado

def basado_en_utilidad(reclamos, estado):
    estado = 0.6 * estado + reclamos
    sospecha = estado / CLIENTES / 0.0004      # cuántas veces más reclamos que lo normal
    utilidad = np.clip(sospecha - 1.5, 0, None) * CLIENTES   # clientes que se recuperarían
    zona = int(np.argmax(utilidad))
    estado[zona] = 0
    return zona, estado

agentes = {"Reactivo": reactivo, "Basado en modelo": basado_en_modelo,
           "Basado en utilidad": basado_en_utilidad}
resultados = {nombre: np.mean([simular(a, semilla=s) for s in range(5)])
              for nombre, a in agentes.items()}
for nombre, valor in resultados.items():
    print(f"{nombre:20s} {valor:6.2f} miles de horas-cliente sin servicio")
"""),
    ("code", """
plt.figure(figsize=(7, 3))
plt.barh(list(resultados), list(resultados.values()), color=["#9bb", "#48a", "#0f6fc6"])
plt.xlabel("Miles de horas-cliente sin servicio (menos es mejor)")
plt.title("Mismo técnico, distinta forma de decidir")
plt.tight_layout()
plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- El reactivo responde al ruido de una sola hora: en la zona centro, con muchos clientes, siempre hay algún reclamo aunque no haya falla.
- El basado en modelo mantiene un estado interno, que es lo que pide un entorno parcialmente observable.
- El basado en utilidad pregunta cuánto vale cada acción: reparar el centro recupera más clientes que reparar la zona rural.
- Ninguno aprende. Un **agente de aprendizaje** podría ajustar el 0,6 de olvido o el umbral de 1,5 con la experiencia.
"""),
    ("md", """
## 2. Por qué un modelo no se termina al entregarlo

En software tradicional, el código define el comportamiento. En un sistema de aprendizaje automático, también lo definen los datos, y los datos cambian. Entrenamos un modelo de prioridad con los reclamos de enero y lo usamos, sin tocarlo, durante un año en el que el comportamiento de los clientes cambia de a poco.
"""),
    ("code", """
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def reclamos_del_mes(mes, n=3000, semilla=0):
    rng = np.random.default_rng(semilla + mes)
    X = rng.normal(size=(n, 3))                # horas de corte, reclamos previos, uso de fibra
    peso_fibra = -1.5 + 0.3 * mes              # el efecto de la fibra cambia mes a mes
    z = 1.5 * X[:, 0] + 1.0 * X[:, 1] + peso_fibra * X[:, 2]
    y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return X, y

modelo = LogisticRegression().fit(*reclamos_del_mes(0))
meses = range(12)
auc = [roc_auc_score(y, modelo.predict_proba(X)[:, 1])
       for X, y in (reclamos_del_mes(m, semilla=100) for m in meses)]

plt.figure(figsize=(7, 3))
plt.plot(list(meses), auc, marker="o")
plt.axhline(0.75, color="gray", linestyle="--", label="mínimo aceptable")
plt.xlabel("Meses desde el entrenamiento"); plt.ylabel("ROC-AUC")
plt.title("El mismo modelo, cada vez peor"); plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:** el código no cambió y el modelo no tiene ningún error, pero a los pocos meses deja de servir. Por eso el ciclo de vida de un sistema de IA no termina en el despliegue, como en CRISP-DM: sigue con monitoreo y reentrenamiento, que es el ciclo de MLOps. Lo vamos a construir en la unidad 4 y automatizar en la unidad 7.
"""),
]

GUIA = [
    ("md", """
En este laboratorio dejamos listo el entorno que vamos a usar toda la cursada: Python con las dependencias fijadas, la estructura del proyecto y el repositorio Git. Después describimos Conecta y el dominio de tu grupo como agentes.

Antes de empezar, creá y activá un entorno virtual desde la terminal, e instalá las dependencias del curso:

```
python -m venv .venv
source .venv/bin/activate        # en Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```
"""),
    ("ejercicio", {
        "consigna": "Escribí la función `versiones`, que recibe una lista de nombres de paquetes y devuelve un diccionario con la versión instalada de cada uno. Si un paquete no está instalado, su versión es `None`. Usá `importlib.metadata.version`.",
        "inicio": """
from importlib.metadata import version, PackageNotFoundError
import sys

def versiones(paquetes):
    resultado = {}
    for p in paquetes:
        ...
    return resultado

print(sys.version)
print(versiones(["numpy", "pandas", "scikit-learn", "paquete-que-no-existe"]))
""",
        "solucion": """
from importlib.metadata import version, PackageNotFoundError
import sys

def versiones(paquetes):
    resultado = {}
    for p in paquetes:
        try:
            resultado[p] = version(p)
        except PackageNotFoundError:
            resultado[p] = None
    return resultado

print(sys.version)
print(versiones(["numpy", "pandas", "scikit-learn", "paquete-que-no-existe"]))
""",
        "comprobacion": """
v = versiones(["numpy", "paquete-que-no-existe"])
assert v["paquete-que-no-existe"] is None
assert v["numpy"] is not None and v["numpy"][0].isdigit()
assert sys.version_info >= (3, 10), "Usá Python 3.10 o posterior"
""",
    }),
    ("ejercicio", {
        "consigna": """
Creá la estructura del proyecto dentro de la carpeta `conecta_tp`. Usá `pathlib` y la lista `CARPETAS`. Cada carpeta lleva un archivo vacío `.gitkeep`, porque Git no guarda carpetas vacías.

| Carpeta | Para qué |
| --- | --- |
| `data/raw` | Datos originales: nunca se editan |
| `data/processed` | Datos limpios, generados por código |
| `notebooks` | Exploración |
| `src` | Código del sistema |
| `tests` | Pruebas automáticas |
| `docs` | Informes, diagramas y ADR |
| `models` | Modelos entrenados (fuera de Git) |
""",
        "inicio": """
from pathlib import Path

RAIZ = Path("conecta_tp")
CARPETAS = ["data/raw", "data/processed", "notebooks", "src", "tests", "docs", "models"]

for carpeta in CARPETAS:
    ...

print(sorted(str(p.relative_to(RAIZ)) for p in RAIZ.rglob("*") if p.is_dir()))
""",
        "solucion": """
from pathlib import Path

RAIZ = Path("conecta_tp")
CARPETAS = ["data/raw", "data/processed", "notebooks", "src", "tests", "docs", "models"]

for carpeta in CARPETAS:
    ruta = RAIZ / carpeta
    ruta.mkdir(parents=True, exist_ok=True)
    (ruta / ".gitkeep").touch()

print(sorted(str(p.relative_to(RAIZ)) for p in RAIZ.rglob("*") if p.is_dir()))
""",
        "comprobacion": """
for c in CARPETAS:
    assert (RAIZ / c).is_dir(), f"falta {c}"
    assert (RAIZ / c / ".gitkeep").exists(), f"falta .gitkeep en {c}"
""",
    }),
    ("ejercicio", {
        "consigna": "Escribí `requirements.txt` con las versiones **fijadas** (`paquete==versión`) de los paquetes de la lista, usando la función del ejercicio 1. Escribí también un `.gitignore` que deje afuera el entorno virtual, los datos crudos y los modelos, y un `README.md` con el nombre del proyecto y cómo instalarlo.",
        "inicio": """
PAQUETES = ["numpy", "pandas", "scikit-learn"]

lineas = ...
(RAIZ / "requirements.txt").write_text("\\n".join(lineas) + "\\n")
(RAIZ / ".gitignore").write_text(...)
(RAIZ / "README.md").write_text(...)
print((RAIZ / "requirements.txt").read_text())
""",
        "solucion": """
PAQUETES = ["numpy", "pandas", "scikit-learn"]

lineas = [f"{p}=={v}" for p, v in versiones(PAQUETES).items()]
(RAIZ / "requirements.txt").write_text("\\n".join(lineas) + "\\n")
(RAIZ / ".gitignore").write_text(".venv/\\n__pycache__/\\ndata/raw/*\\n!data/raw/.gitkeep\\nmodels/*\\n!models/.gitkeep\\n")
(RAIZ / "README.md").write_text(
    "# Conecta: priorización de reclamos\\n\\n"
    "## Instalación\\n\\n"
    "```\\npython -m venv .venv\\nsource .venv/bin/activate\\npip install -r requirements.txt\\n```\\n")
print((RAIZ / "requirements.txt").read_text())
""",
        "comprobacion": """
req = (RAIZ / "requirements.txt").read_text().split()
assert len(req) == len(PAQUETES) and all("==" in r for r in req), "cada línea tiene que ser paquete==versión"
ignorado = (RAIZ / ".gitignore").read_text()
assert ".venv" in ignorado and "models" in ignorado
assert (RAIZ / "README.md").read_text().startswith("# ")
""",
    }),
    ("ejercicio", {
        "consigna": "Inicializá el repositorio y hacé el primer commit desde Python con `subprocess`. Las opciones `-c user.name=... -c user.email=...` permiten hacer el commit aunque Git no esté configurado en la máquina; en tu computadora, configurá tu nombre y correo una sola vez con `git config --global`.",
        "inicio": """
import subprocess

def git(*args):
    r = subprocess.run(["git", "-c", "user.name=Estudiante", "-c", "user.email=estudiante@example.com", *args],
                       cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip()

git("init", "-q")
...                      # agregá todos los archivos
...                      # hacé el commit "Estructura inicial"
print(git("log", "--oneline"))
""",
        "solucion": """
import subprocess

def git(*args):
    r = subprocess.run(["git", "-c", "user.name=Estudiante", "-c", "user.email=estudiante@example.com", *args],
                       cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip()

git("init", "-q")
git("add", ".")
git("commit", "-q", "-m", "Estructura inicial")
print(git("log", "--oneline"))
""",
        "comprobacion": """
assert "Estructura inicial" in git("log", "--oneline")
assert "requirements.txt" in git("ls-files")
assert "models/.gitkeep" in git("ls-files")
""",
    }),
    ("md", """
## Conecta como agente

Un sistema de IA en producción es un agente: percibe, decide y actúa. Antes de diseñarlo, lo describimos con **PEAS**: medida de desempeño (*Performance*), entorno (*Environment*), actuadores (*Actuators*) y sensores (*Sensors*).
"""),
    ("ejercicio", {
        "consigna": "Completá la descripción PEAS de Conecta y clasificá su entorno con las seis propiedades vistas en clase. Después, hacé lo mismo con el dominio de tu grupo en `mi_dominio`.",
        "inicio": """
conecta = {
    "desempeño": ["tiempo de resolución", ...],
    "entorno": ...,
    "actuadores": ...,
    "sensores": ...,
    "propiedades": {"observable": ..., "determinista": ..., "episódico": ...,
                    "estático": ..., "discreto": ..., "agentes": ...},
}
mi_dominio = ...
""",
        "solucion": """
conecta = {
    "desempeño": ["tiempo de resolución", "reclamos repetidos a 7 días", "costo de visitas"],
    "entorno": "clientes, red de fibra y cobre, técnicos y operadores",
    "actuadores": ["priorizar", "responder", "abrir visita técnica", "escalar a una persona"],
    "sensores": ["texto del reclamo", "historial del cliente", "estado de la red"],
    "propiedades": {"observable": "parcial", "determinista": "estocástico", "episódico": "secuencial",
                    "estático": "dinámico", "discreto": "discreto", "agentes": "varios"},
}
mi_dominio = {
    "desempeño": ["consultas resueltas en el día"],
    "entorno": "mesa de ayuda de ejemplo",
    "actuadores": ["derivar", "responder"],
    "sensores": ["texto de la consulta"],
    "propiedades": {"observable": "parcial", "determinista": "estocástico", "episódico": "episódico",
                    "estático": "dinámico", "discreto": "discreto", "agentes": "varios"},
}
""",
        "comprobacion": """
for d in (conecta, mi_dominio):
    assert set(d) == {"desempeño", "entorno", "actuadores", "sensores", "propiedades"}
    assert len(d["propiedades"]) == 6 and ... not in d["propiedades"].values()
assert conecta["propiedades"]["observable"] == "parcial", "¿Conecta ve directamente si hay una falla de red?"
""",
    }),
    ("ejercicio", {
        "consigna": "Programá un **agente reactivo simple** para Conecta: una función que recibe la percepción de un reclamo (un diccionario) y devuelve una acción con reglas condición-acción. Reglas: si el cliente no tiene servicio y hay vecinos sin servicio, `avisar_corte_masivo`; si no tiene servicio, `abrir_visita`; si reclama por lentitud, `diagnostico_remoto`; en cualquier otro caso, `responder`. ¿Qué no puede hacer este agente que sí podría uno basado en modelo?",
        "inicio": """
def agente_reactivo(percepcion):
    ...

casos = [
    {"sin_servicio": True, "vecinos_sin_servicio": True, "tipo": "corte"},
    {"sin_servicio": True, "vecinos_sin_servicio": False, "tipo": "corte"},
    {"sin_servicio": False, "vecinos_sin_servicio": False, "tipo": "lentitud"},
    {"sin_servicio": False, "vecinos_sin_servicio": False, "tipo": "factura"},
]
for c in casos:
    print(c, "->", agente_reactivo(c))
""",
        "solucion": """
def agente_reactivo(percepcion):
    if percepcion["sin_servicio"] and percepcion["vecinos_sin_servicio"]:
        return "avisar_corte_masivo"
    if percepcion["sin_servicio"]:
        return "abrir_visita"
    if percepcion["tipo"] == "lentitud":
        return "diagnostico_remoto"
    return "responder"

casos = [
    {"sin_servicio": True, "vecinos_sin_servicio": True, "tipo": "corte"},
    {"sin_servicio": True, "vecinos_sin_servicio": False, "tipo": "corte"},
    {"sin_servicio": False, "vecinos_sin_servicio": False, "tipo": "lentitud"},
    {"sin_servicio": False, "vecinos_sin_servicio": False, "tipo": "factura"},
]
for c in casos:
    print(c, "->", agente_reactivo(c))
# No recuerda nada: si el mismo cliente reclama tres veces en una semana, lo trata igual las tres.
""",
        "comprobacion": """
assert [agente_reactivo(c) for c in casos] == ["avisar_corte_masivo", "abrir_visita", "diagnostico_remoto", "responder"]
""",
    }),
]
