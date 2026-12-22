TITULO = "MLOps: versionado, CI/CD, monitoreo y reentrenamiento"

DEMO = [
    ("md", """
## 1. Doce semanas de Conecta en producción

Entrenamos el modelo de prioridad en la semana 0 y lo dejamos funcionando doce semanas, sin tocarlo. En el medio pasan dos cosas:

- **Semanas 5 a 8:** una tormenta. Llegan muchos más reclamos por corte, pero un corte sigue siendo igual de urgente que antes.
- **Desde la semana 9:** Conecta lanza un SLA nuevo para el plan pro. Los reclamos de clientes pro pasan a ser urgentes casi siempre, y un corte de otros planes ya no es tan urgente. Los reclamos que entran son iguales que antes.

Cada semana miramos tres señales: el **PSI** del tipo de reclamo (no necesita etiquetas), la **proporción de reclamos que el modelo marca como urgentes** (tampoco) y el **AUC** (necesita saber cuáles eran urgentes de verdad).

**Antes de correr, preguntá al curso:** ¿qué señal se mueve con la tormenta? ¿Y con el SLA nuevo?
"""),
    ("code", """
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
warnings.filterwarnings("ignore")

TIPOS = ["corte", "lentitud", "factura"]

def semana(s, n=2000):
    rng = np.random.default_rng(100 + s)
    p_tipo = [0.60, 0.22, 0.18] if 5 <= s <= 8 else [1/3, 1/3, 1/3]      # tormenta: más cortes
    df = pd.DataFrame({
        "tipo": rng.choice(TIPOS, n, p=p_tipo),
        "plan": rng.choice(["basico", "hogar", "pro"], n),
        "antiguedad_meses": rng.integers(1, 120, n).astype(float),
        "reclamos_previos": rng.poisson(1.5, n),
        "red_degradada": rng.integers(0, 2, n),
    })
    z = (1.6 * (df["tipo"] == "corte") + 0.5 * df["reclamos_previos"]
         + 1.2 * df["red_degradada"] - 0.01 * df["antiguedad_meses"] - 1.6)
    if s >= 9:                                                            # SLA nuevo: cambia P(y | X)
        z = z + 2.5 * (df["plan"] == "pro") - 1.6 * (df["tipo"] == "corte") * (df["plan"] != "pro")
    df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return df

entrenamiento = semana(0, 5000)
COLUMNAS = pd.get_dummies(entrenamiento.drop(columns="urgente"), dtype=float).columns
def matriz(d):
    return pd.get_dummies(d.drop(columns="urgente"), dtype=float).reindex(columns=COLUMNAS, fill_value=0)
modelo = LogisticRegression(max_iter=1000).fit(matriz(entrenamiento), entrenamiento["urgente"])

def psi_categorica(ref, act):
    r = ref.value_counts(normalize=True).reindex(TIPOS, fill_value=0).clip(1e-6)
    a = act.value_counts(normalize=True).reindex(TIPOS, fill_value=0).clip(1e-6)
    return float(((a - r) * np.log(a / r)).sum())

filas = []
for s in range(1, 13):
    d = semana(s)
    p = modelo.predict_proba(matriz(d))[:, 1]
    filas.append({"semana": s, "psi_tipo": psi_categorica(entrenamiento["tipo"], d["tipo"]),
                  "pred_urgentes": (p >= 0.5).mean(), "auc": roc_auc_score(d["urgente"], p)})
monitor = pd.DataFrame(filas).set_index("semana")
monitor.round(3).T
"""),
    ("code", """
fig, ejes = plt.subplots(1, 3, figsize=(12, 3.2), sharex=True)
for ax, (col, titulo, umbral) in zip(ejes, [("psi_tipo", "PSI del tipo de reclamo", 0.25),
                                            ("pred_urgentes", "Marcados como urgentes", None),
                                            ("auc", "AUC (necesita etiquetas)", 0.72)]):
    ax.plot(monitor.index, monitor[col], marker="o")
    ax.axvspan(4.5, 8.5, color="orange", alpha=0.15)
    ax.axvspan(8.5, 12.5, color="crimson", alpha=0.10)
    if umbral is not None:
        ax.axhline(umbral, color="gray", linestyle="--")
    ax.set_title(titulo); ax.set_xlabel("Semana")
ejes[0].text(6.5, monitor["psi_tipo"].max() * 0.5, "tormenta", ha="center")
ejes[0].text(10.5, monitor["psi_tipo"].max() * 0.5, "SLA nuevo", ha="center")
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- **Tormenta (deriva de datos):** cambia P(X). El PSI salta y el modelo marca más reclamos como urgentes, pero el AUC no cae: el modelo sigue acertando, solo que llegan más cortes. Una alerta acá dispara una revisión, no un reentrenamiento automático.
- **SLA nuevo (deriva de concepto):** cambia P(y | X). El PSI y la proporción de urgentes no se mueven, porque los reclamos que entran son los mismos. Solo el AUC lo ve, y para el AUC hacen falta etiquetas.
- Es la pregunta de la clase: todas las variables con PSI bajo y el AUC que cae de 0,78 a menos de 0,70.
"""),
    ("md", """
## 2. Las etiquetas llegan tarde

En Conecta, saber si un reclamo era urgente de verdad lleva tiempo: hay que esperar la visita técnica y el cierre. Supongamos que la etiqueta llega **3 semanas** después. ¿En qué semana se entera el equipo de cada problema?
"""),
    ("code", """
DEMORA = 3
primera = lambda serie: int(serie[serie].index.min())

psi_alerta = primera(monitor["psi_tipo"] > 0.25)
auc_cae = primera(monitor["auc"] < 0.72)
print(f"Tormenta: empieza en la semana 5, el PSI avisa en la semana {psi_alerta}")
print(f"SLA nuevo: empieza en la semana 9, el AUC cae en la semana {auc_cae}, "
      f"pero con etiquetas a {DEMORA} semanas el tablero lo muestra en la semana {auc_cae + DEMORA}")

visto = monitor["auc"].copy()
visto.index = visto.index + DEMORA                    # cada AUC se conoce DEMORA semanas después
plt.figure(figsize=(7, 3))
plt.plot(monitor.index, monitor["auc"], marker="o", alpha=0.35, label="AUC real (nadie lo ve)")
plt.plot(visto.index, visto.values, marker="o", label="AUC en el tablero")
plt.axvline(9, color="crimson", linestyle=":", label="Empieza el SLA nuevo")
plt.axhline(0.72, color="gray", linestyle="--")
plt.xlabel("Semana del calendario"); plt.ylabel("AUC"); plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- La deriva de datos se ve enseguida, porque solo usa las entradas. La de concepto se ve recién cuando llegan las etiquetas: tres semanas de prioridades equivocadas.
- Mientras tanto, conviene mirar señales intermedias que lleguen antes: reclamos repetidos a 7 días, reclamos escalados por un operador, quejas por demora.
- Pregunta para el curso: en el dominio de su grupo, ¿cuánto tarda en llegar la etiqueta verdadera?
"""),
    ("md", """
## 3. Las etiquetas llegan sesgadas

Ahora el modelo decide: los reclamos con probabilidad ≥ 0,5 van a un técnico, que confirma si eran urgentes. Los demás reciben una respuesta automática y **nunca se etiquetan**. Medimos el desempeño solo con lo que se etiquetó, como haría un tablero ingenuo.
"""),
    ("code", """
d = semana(4, n=20000)
p = modelo.predict_proba(matriz(d))[:, 1]
escalado = p >= 0.5                                   # lo único que se etiqueta

rng = np.random.default_rng(0)
exploracion = (~escalado) & (rng.random(len(d)) < 0.05)   # 5 % al azar de los no escalados

y = d["urgente"].to_numpy()
print(f"Urgentes reales que nunca se etiquetan: {(y[~escalado] == 1).sum()} de {(y == 1).sum()}")
print(f"AUC real, con todos los reclamos:       {roc_auc_score(y, p):.3f}")
print(f"AUC medido solo con los escalados:       {roc_auc_score(y[escalado], p[escalado]):.3f}")
print(f"Precisión medida con los escalados:      {y[escalado].mean():.3f}")

# Con el grupo de exploración, cada reclamo no escalado etiquetado representa a 20 (1 / 0,05)
etiq = escalado | exploracion
peso = np.where(escalado, 1.0, 1 / 0.05)[etiq]
print(f"AUC con exploración y pesos:             {roc_auc_score(y[etiq], p[etiq], sample_weight=peso):.3f}")
"""),
    ("md", """
**Para comentar en clase:**

- Mirando solo lo escalado, el AUC parece mucho peor de lo que es, y no hay forma de saber cuántos urgentes se escaparon: justo esos nunca se etiquetan.
- Si se reentrena solo con lo etiquetado, el modelo aprende de una población que él mismo eligió, y el sesgo se refuerza.
- La salida es un **grupo de exploración**: una muestra al azar de lo que el sistema dejó pasar, que también se revisa. Con pesos, la estimación vuelve a acercarse al valor real.
- Pasa lo mismo en fraude (solo se etiqueta lo investigado) y en créditos (solo se conoce la mora de los aprobados).
"""),
]

GUIA = [
    ("md", """
En este laboratorio sumamos las piezas de operación al servicio de la primera parte: un monitor de deriva, pruebas automáticas del contrato, registros de cada pedido con un endpoint de métricas, versionado de datos y una decisión de reentrenamiento contra el champion.

Corré primero esta celda: entrena el modelo y escribe `contrato.py` y `main.py`, los mismos de la primera parte.
"""),
    ("code", """
import warnings
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
warnings.filterwarnings("ignore")

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]

def reclamos(n=5000, semilla=42, sla_pro=False):
    rng = np.random.default_rng(semilla)
    df = pd.DataFrame({
        "tipo": rng.choice(["corte", "lentitud", "factura"], n),
        "plan": rng.choice(["basico", "hogar", "pro"], n),
        "zona": rng.choice(["norte", "sur", "centro", "oeste"], n),
        "antiguedad_meses": rng.integers(1, 120, n).astype(float),
        "reclamos_previos": rng.poisson(1.5, n),
        "red_degradada": rng.integers(0, 2, n),
    })
    z = (1.6 * (df["tipo"] == "corte") + 0.5 * df["reclamos_previos"]
         + 1.2 * df["red_degradada"] - 0.01 * df["antiguedad_meses"] - 1.6)
    if sla_pro:      # después del SLA nuevo del plan pro (lo usamos en el ejercicio 6)
        z = z + 2.5 * (df["plan"] == "pro") - 1.6 * (df["tipo"] == "corte") * (df["plan"] != "pro")
    df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return df

def nuevo_modelo():
    prep = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                              OneHotEncoder(handle_unknown="ignore")), CAT)])
    return make_pipeline(prep, LogisticRegression(max_iter=1000))

df = reclamos()
champion = nuevo_modelo().fit(df[NUM + CAT], df["urgente"])
joblib.dump(champion, "modelo.joblib")

Path("contrato.py").write_text('''from typing import Literal

from pydantic import BaseModel, Field

class Reclamo(BaseModel):
    tipo: Literal["corte", "lentitud", "factura"]
    plan: Literal["basico", "hogar", "pro"]
    zona: str
    antiguedad_meses: float = Field(ge=0)
    reclamos_previos: int = Field(ge=0)
    red_degradada: int = Field(ge=0, le=1)

class Prioridad(BaseModel):
    urgente: bool
    probabilidad: float
''')
Path("main.py").write_text('''import joblib
import pandas as pd
from fastapi import FastAPI
from contrato import Prioridad, Reclamo

app = FastAPI(title="Conecta: prioridad de reclamos")
modelo = joblib.load("modelo.joblib")  # una sola vez, al iniciar

@app.get("/health")
def salud() -> dict:
    return {"estado": "ok"}

@app.post("/predict")
def predecir(r: Reclamo) -> Prioridad:
    p = float(modelo.predict_proba(pd.DataFrame([r.model_dump()]))[0, 1])
    return Prioridad(urgente=p >= 0.5, probabilidad=round(p, 3))
''')
Path("tests").mkdir(exist_ok=True)
print("Listo:", sorted(p.name for p in Path(".").glob("*.py")), "y modelo.joblib")
"""),
    ("md", """
## Monitor de deriva

El **PSI** (*Population Stability Index*) compara la distribución de una variable en el entrenamiento (la referencia) con la de ahora: PSI = Σ (a − r) · ln(a / r), donde r y a son las proporciones de cada intervalo. Menos de 0,1 es estable; de 0,1 a 0,25, deriva moderada; más de 0,25, deriva grande.
"""),
    ("ejercicio", {
        "consigna": """
Escribí la función `psi(ref, act, bins=10)` para una variable numérica:

1. Calculá los cortes en los deciles de `ref` con `np.quantile(ref, np.linspace(0, 1, bins + 1))`.
2. Reemplazá el primer corte por `-np.inf` y el último por `np.inf`, para que entren valores nuevos fuera del rango.
3. Calculá la proporción de `ref` y de `act` en cada intervalo con `np.histogram`.
4. Evitá dividir por cero con `np.clip(..., 1e-6, None)` y devolvé la suma de la fórmula.

Después aplicala a la antigüedad del cliente y completá con la prueba de Kolmogorov-Smirnov (`ks_2samp`).
""",
        "inicio": """
from scipy.stats import ks_2samp

def psi(ref, act, bins=10):
    \"\"\"Population Stability Index con cortes en los deciles de ref.\"\"\"
    cortes = ...
    ...
    r = ...
    a = ...
    r, a = np.clip(r, 1e-6, None), np.clip(a, 1e-6, None)
    return ...

rng = np.random.default_rng(7)
ref = rng.gamma(2, 20, 5000)  # antigüedad al entrenar (meses)
hoy = rng.gamma(2, 14, 1000)  # esta semana: más clientes nuevos
valor = psi(ref, hoy)
ks = ...
control = psi(ref, rng.gamma(2, 20, 1000))
print(f"PSI {valor:.3f} | KS {ks.statistic:.3f} | p {ks.pvalue:.1e} | control {control:.3f}")
if valor > 0.25:
    print("ALERTA: deriva grande en antiguedad_meses")
""",
        "solucion": """
from scipy.stats import ks_2samp

def psi(ref, act, bins=10):
    \"\"\"Population Stability Index con cortes en los deciles de ref.\"\"\"
    cortes = np.quantile(ref, np.linspace(0, 1, bins + 1))
    cortes[0], cortes[-1] = -np.inf, np.inf
    r = np.histogram(ref, cortes)[0] / len(ref)
    a = np.histogram(act, cortes)[0] / len(act)
    r, a = np.clip(r, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - r) * np.log(a / r)))

rng = np.random.default_rng(7)
ref = rng.gamma(2, 20, 5000)  # antigüedad al entrenar (meses)
hoy = rng.gamma(2, 14, 1000)  # esta semana: más clientes nuevos
valor = psi(ref, hoy)
ks = ks_2samp(ref, hoy)
control = psi(ref, rng.gamma(2, 20, 1000))
print(f"PSI {valor:.3f} | KS {ks.statistic:.3f} | p {ks.pvalue:.1e} | control {control:.3f}")
if valor > 0.25:
    print("ALERTA: deriva grande en antiguedad_meses")
""",
        "comprobacion": """
assert abs(valor - 0.263) < 0.005, f"se esperaba PSI 0,263 y dio {valor:.3f}"
assert abs(ks.statistic - 0.204) < 0.005 and ks.pvalue < 0.001
assert control < 0.1, "sin deriva, el PSI tiene que ser chico"
assert psi(ref, ref) < 1e-9, "una distribución contra sí misma da PSI 0"
assert psi(ref, ref + 1000) > 1, "valores fuera del rango tienen que caer en el último intervalo"
""",
    }),
    ("ejercicio", {
        "consigna": """
Para variables categóricas, los "intervalos" son las categorías. Escribí `psi_categorica(ref, act)`, que recibe dos `Series` con el tipo de reclamo y calcula el PSI con las proporciones de cada categoría (`value_counts(normalize=True)`). Una categoría que no aparece en una de las dos tiene proporción 0: usá `reindex(..., fill_value=0)` con la unión de las categorías y después `clip`.

Probala con el ejemplo de la clase: entrenamiento 30 % corte, 45 % lentitud y 25 % factura; esta semana, 50 %, 33 % y 17 %.
""",
        "inicio": """
def psi_categorica(ref, act):
    categorias = sorted(set(ref) | set(act))
    r = ...
    a = ...
    return ...

entrenamiento = pd.Series(["corte"] * 30 + ["lentitud"] * 45 + ["factura"] * 25)
esta_semana = pd.Series(["corte"] * 50 + ["lentitud"] * 33 + ["factura"] * 17)
print(f"PSI del tipo de reclamo: {psi_categorica(entrenamiento, esta_semana):.3f}")
""",
        "solucion": """
def psi_categorica(ref, act):
    categorias = sorted(set(ref) | set(act))
    r = ref.value_counts(normalize=True).reindex(categorias, fill_value=0).clip(1e-6)
    a = act.value_counts(normalize=True).reindex(categorias, fill_value=0).clip(1e-6)
    return float(((a - r) * np.log(a / r)).sum())

entrenamiento = pd.Series(["corte"] * 30 + ["lentitud"] * 45 + ["factura"] * 25)
esta_semana = pd.Series(["corte"] * 50 + ["lentitud"] * 33 + ["factura"] * 17)
print(f"PSI del tipo de reclamo: {psi_categorica(entrenamiento, esta_semana):.3f}")
""",
        "comprobacion": """
assert abs(psi_categorica(entrenamiento, esta_semana) - 0.170) < 0.001, "en la clase dio 0,170"
assert psi_categorica(df["tipo"], reclamos(semilla=1)["tipo"]) < 0.01, "mismo proceso: sin deriva"
nueva = pd.Series(["corte", "lentitud", "factura", "mudanza"] * 25)
assert psi_categorica(df["tipo"], nueva) > 0.25, "una categoría nueva tiene que dar deriva"
""",
    }),
    ("md", """
## Pruebas del contrato

Las pruebas viven en `tests/test_api.py` y se corren con `python -m pytest -q`, igual que en el CI. Usan `TestClient`, así que no hace falta levantar el servidor.
"""),
    ("ejercicio", {
        "consigna": """
Completá `tests/test_api.py` con tres pruebas:

- `test_respuesta_cumple_el_contrato`: un reclamo válido devuelve 200, la respuesta tiene exactamente los campos `urgente` y `probabilidad`, y la probabilidad está entre 0 y 1.
- `test_tipo_invalido_devuelve_422`: con `tipo` igual a `"otro"`, el estado es 422.
- `test_antiguedad_negativa_devuelve_422`: con `antiguedad_meses` igual a -1, el estado es 422.

La celda siguiente corre `pytest` en un proceso aparte, como lo haría el CI.
""",
        "inicio": """
%%writefile tests/test_api.py
from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3,
           "red_degradada": 1}

def test_respuesta_cumple_el_contrato():
    r = cliente.post("/predict", json=RECLAMO)
    assert r.status_code == 200
    ...

def test_tipo_invalido_devuelve_422():
    ...

def test_antiguedad_negativa_devuelve_422():
    ...
""",
        "solucion": """
%%writefile tests/test_api.py
from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3,
           "red_degradada": 1}

def test_respuesta_cumple_el_contrato():
    r = cliente.post("/predict", json=RECLAMO)
    assert r.status_code == 200
    assert set(r.json()) == {"urgente", "probabilidad"}
    assert 0 <= r.json()["probabilidad"] <= 1

def test_tipo_invalido_devuelve_422():
    r = cliente.post("/predict", json={**RECLAMO, "tipo": "otro"})
    assert r.status_code == 422

def test_antiguedad_negativa_devuelve_422():
    r = cliente.post("/predict", json={**RECLAMO, "antiguedad_meses": -1})
    assert r.status_code == 422
""",
        "comprobacion": """
import subprocess, sys
salida = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--color=no", "tests"],
                        capture_output=True, text=True)
print(salida.stdout[-400:])
assert salida.returncode == 0, "alguna prueba falla: mirá la salida de pytest"
assert "3 passed" in salida.stdout, "tienen que ser tres pruebas"
""",
    }),
    ("md", """
## El workflow de CI

En el repositorio, este archivo hace que GitHub Actions corra las pruebas en cada push y pull request. Guardalo en `.github/workflows/ci.yml`, hacé un push y mirá la pestaña **Actions**:

```yaml
name: ci
on: [push, pull_request]

jobs:
  pruebas:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Instalar dependencias
        run: pip install -r requirements.txt
      - name: Obtener el modelo
        run: python entrenar.py  # o dvc pull con un secreto
      - name: Pruebas
        run: python -m pytest -q
      - name: Construir la imagen
        run: docker build -t conecta-api:${{ github.sha }} .
```

Si una prueba falla, el workflow se corta y la imagen no se construye.
"""),
    ("md", """
## En casa

Lo que sigue queda para completar en casa: registros y métricas del servicio, versionado de datos con DVC y la decisión de reentrenar. Es parte de la Entrega 3.
"""),
    ("ejercicio", {
        "consigna": """
Agregá al servicio un **registro por pedido** y un endpoint de métricas. El middleware `registrar` envuelve cada pedido:

1. Mide cuánto tarda `call_next(request)` en milisegundos.
2. Actualiza `estado`: suma un pedido, suma un error si el código es 400 o más, y agrega la latencia.
3. Arma un registro con `id` (un `uuid4`), `ruta`, `estado` (el código HTTP), `ms` (redondeado a 1 decimal) y `modelo` (la versión). Lo guarda en `registros` y lo escribe en el log como una línea JSON.

`/metrics` devuelve la cantidad de pedidos, de errores y la latencia p95.
""",
        "inicio": """
import importlib, json, logging, sys, time, uuid
from collections import deque
from fastapi import Request
from fastapi.testclient import TestClient
import main
importlib.reload(main)          # una app nueva cada vez que corrés la celda
app = main.app

VERSION = "prioridad-v1"
log = logging.getLogger("conecta")
log.setLevel(logging.INFO)
if not log.handlers:
    log.addHandler(logging.StreamHandler(sys.stdout))
estado = {"pedidos": 0, "errores": 0, "lat": deque(maxlen=1000)}
registros = []

@app.middleware("http")
async def registrar(request: Request, call_next):
    t0 = time.perf_counter()
    resp = await call_next(request)
    ms = ...
    ...                         # actualizar estado
    registro = ...
    registros.append(registro)
    log.info(json.dumps(registro))
    return resp

@app.get("/metrics")
def metricas() -> dict:
    lat = sorted(estado["lat"]) or [0.0]
    return {"pedidos": estado["pedidos"], "errores": estado["errores"],
            "p95_ms": round(lat[int(0.95 * (len(lat) - 1))], 1)}

cliente = TestClient(app)
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3, "red_degradada": 1}
for i in range(8):
    cliente.post("/predict", json=RECLAMO)
cliente.post("/predict", json={**RECLAMO, "tipo": "otro"})
cliente.get("/health")
print(cliente.get("/metrics").json())
""",
        "solucion": """
import importlib, json, logging, sys, time, uuid
from collections import deque
from fastapi import Request
from fastapi.testclient import TestClient
import main
importlib.reload(main)          # una app nueva cada vez que corrés la celda
app = main.app

VERSION = "prioridad-v1"
log = logging.getLogger("conecta")
log.setLevel(logging.INFO)
if not log.handlers:
    log.addHandler(logging.StreamHandler(sys.stdout))
estado = {"pedidos": 0, "errores": 0, "lat": deque(maxlen=1000)}
registros = []

@app.middleware("http")
async def registrar(request: Request, call_next):
    t0 = time.perf_counter()
    resp = await call_next(request)
    ms = (time.perf_counter() - t0) * 1000
    estado["pedidos"] += 1
    estado["errores"] += int(resp.status_code >= 400)
    estado["lat"].append(ms)
    registro = {"id": str(uuid.uuid4()), "ruta": request.url.path,
                "estado": resp.status_code, "ms": round(ms, 1), "modelo": VERSION}
    registros.append(registro)
    log.info(json.dumps(registro))
    return resp

@app.get("/metrics")
def metricas() -> dict:
    lat = sorted(estado["lat"]) or [0.0]
    return {"pedidos": estado["pedidos"], "errores": estado["errores"],
            "p95_ms": round(lat[int(0.95 * (len(lat) - 1))], 1)}

cliente = TestClient(app)
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3, "red_degradada": 1}
for i in range(8):
    cliente.post("/predict", json=RECLAMO)
cliente.post("/predict", json={**RECLAMO, "tipo": "otro"})
cliente.get("/health")
print(cliente.get("/metrics").json())
""",
        "comprobacion": """
m = cliente.get("/metrics").json()
assert m["pedidos"] >= 11 and m["errores"] == 1, m
assert 0 < m["p95_ms"] < 300
assert set(registros[0]) == {"id", "ruta", "estado", "ms", "modelo"}
assert [r["estado"] for r in registros[:10]] == [200] * 8 + [422, 200]
assert registros[0]["ruta"] == "/predict" and registros[0]["modelo"] == VERSION
assert len({r["id"] for r in registros}) == len(registros), "cada pedido necesita un id distinto"
""",
    }),
    ("md", """
## Versionar los datos

Git no está hecho para archivos de datos grandes. **DVC** resuelve eso así: guarda el archivo en una caché (y en un almacenamiento remoto) con su **hash** como nombre, y en Git deja solo un archivo chico, el `.dvc`, que dice qué hash corresponde a cada versión. Cada commit fija así una versión de los datos.

En tu repositorio, los comandos son estos:

```bash
pip install dvc
dvc init                                    # crea .dvc/ en el repositorio
dvc remote add -d almacen /srv/dvc-conecta  # o s3://, gs://, ssh://
dvc add data/reclamos.csv                   # crea data/reclamos.csv.dvc
git add data/reclamos.csv.dvc data/.gitignore .dvc/config
git commit -m "Datos de entrenamiento, versión 1"
dvc push                                    # sube los datos al remoto

# En otra máquina o en el CI
git clone <repositorio> && cd conecta
dvc pull                                    # baja la versión que pide el commit
```

En el ejercicio armamos la misma idea a mano, con `hashlib` y Git, para ver qué pasa por dentro.
"""),
    ("ejercicio", {
        "consigna": """
Completá las dos funciones de nuestro mini DVC:

- `agregar(ruta)`: calcula el MD5 del archivo, lo copia a la caché como `.cache/<md5>`, escribe el puntero `<ruta>.dvc` con el hash y devuelve el hash. Es lo que hace `dvc add`.
- `recuperar(ruta, commit)`: lee el puntero tal como estaba en ese commit (`git show <commit>:<ruta>.dvc`) y copia el archivo correspondiente desde la caché. Es lo que hace `git checkout` seguido de `dvc checkout`.

Las funciones `md5` y `git` ya están. La celda guarda dos versiones de los reclamos y después recupera la primera.
""",
        "inicio": """
import hashlib, shutil, subprocess

REPO = Path("conecta_datos")
(REPO / "data").mkdir(parents=True, exist_ok=True)
CACHE = REPO / ".cache"
CACHE.mkdir(exist_ok=True)

def git(*args):
    r = subprocess.run(["git", "-c", "user.name=Estudiante", "-c", "user.email=estudiante@example.com", *args],
                       cwd=REPO, capture_output=True, text=True)
    return r.stdout.strip()

def md5(ruta):
    return hashlib.md5(Path(ruta).read_bytes()).hexdigest()

def agregar(ruta):
    h = ...
    ...                                   # copiar a la caché
    ...                                   # escribir el puntero ruta.dvc con "md5: <hash>"
    return h

def recuperar(ruta, commit):
    puntero = git("show", f"{commit}:{Path(ruta).relative_to(REPO).as_posix()}.dvc")
    h = ...
    ...                                   # copiar desde la caché a ruta

git("init", "-q")
(REPO / ".gitignore").write_text(".cache/\\n")                   # la caché tampoco (DVC la sube al remoto)
(REPO / "data" / ".gitignore").write_text("reclamos.csv\\n")     # el CSV no entra en Git
datos = REPO / "data" / "reclamos.csv"

df.head(1000).to_csv(datos, index=False)
h1 = agregar(datos)
git("add", "."); git("commit", "-q", "-m", "Datos de entrenamiento, versión 1")

df.head(3000).to_csv(datos, index=False)                         # llegan más reclamos
h2 = agregar(datos)
git("add", "."); git("commit", "-q", "-m", "Datos de entrenamiento, versión 2")

recuperar(datos, "HEAD~1")
print(git("log", "--oneline"))
print("Archivos en Git:", git("ls-files").split())
print(f"v1 {h1[:8]} | v2 {h2[:8]} | recuperado {md5(datos)[:8]} con {len(pd.read_csv(datos))} filas")
""",
        "solucion": """
import hashlib, shutil, subprocess

REPO = Path("conecta_datos")
(REPO / "data").mkdir(parents=True, exist_ok=True)
CACHE = REPO / ".cache"
CACHE.mkdir(exist_ok=True)

def git(*args):
    r = subprocess.run(["git", "-c", "user.name=Estudiante", "-c", "user.email=estudiante@example.com", *args],
                       cwd=REPO, capture_output=True, text=True)
    return r.stdout.strip()

def md5(ruta):
    return hashlib.md5(Path(ruta).read_bytes()).hexdigest()

def agregar(ruta):
    h = md5(ruta)
    shutil.copy(ruta, CACHE / h)
    Path(f"{ruta}.dvc").write_text(f"md5: {h}\\n")
    return h

def recuperar(ruta, commit):
    puntero = git("show", f"{commit}:{Path(ruta).relative_to(REPO).as_posix()}.dvc")
    h = puntero.split("md5:")[1].strip()
    shutil.copy(CACHE / h, ruta)

git("init", "-q")
(REPO / ".gitignore").write_text(".cache/\\n")                   # la caché tampoco (DVC la sube al remoto)
(REPO / "data" / ".gitignore").write_text("reclamos.csv\\n")     # el CSV no entra en Git
datos = REPO / "data" / "reclamos.csv"

df.head(1000).to_csv(datos, index=False)
h1 = agregar(datos)
git("add", "."); git("commit", "-q", "-m", "Datos de entrenamiento, versión 1")

df.head(3000).to_csv(datos, index=False)                         # llegan más reclamos
h2 = agregar(datos)
git("add", "."); git("commit", "-q", "-m", "Datos de entrenamiento, versión 2")

recuperar(datos, "HEAD~1")
print(git("log", "--oneline"))
print("Archivos en Git:", git("ls-files").split())
print(f"v1 {h1[:8]} | v2 {h2[:8]} | recuperado {md5(datos)[:8]} con {len(pd.read_csv(datos))} filas")
""",
        "comprobacion": """
assert h1 != h2, "dos versiones distintas tienen hashes distintos"
assert (CACHE / h1).exists() and (CACHE / h2).exists(), "las dos versiones tienen que estar en la caché"
assert md5(datos) == h1 and len(pd.read_csv(datos)) == 1000, "tenía que volver la versión 1"
en_git = git("ls-files").split()
assert "data/reclamos.csv.dvc" in en_git and "data/reclamos.csv" not in en_git, "en Git va el puntero, no el CSV"
assert not any(f.startswith(".cache") for f in en_git), "la caché no va a Git"
""",
    }),
    ("md", """
## ¿Reentrenar?

Pasaron unas semanas desde el SLA nuevo del plan pro: cambió la relación entre los reclamos y la urgencia (deriva de concepto). Ya llegaron las etiquetas de las últimas cuatro semanas. La regla es la de la clase: se reentrena con el **mismo pipeline** y una **ventana reciente**, y el candidato reemplaza al champion solo si le gana en datos recientes que ninguno de los dos usó para entrenar.
"""),
    ("ejercicio", {
        "consigna": """
1. Entrená `candidato` con `nuevo_modelo()` usando las tres primeras semanas recientes (`ventana`).
2. Medí el AUC del `champion` y del `candidato` en la última semana (`ultima`), que ninguno vio.
3. Escribí `decidir(auc_candidato, auc_champion, margen=0.01)`: devuelve `"promover"` si el candidato le gana al champion por más del margen, y `"mantener"` en otro caso.
""",
        "inicio": """
from sklearn.metrics import roc_auc_score

recientes = [reclamos(n=1500, semilla=200 + s, sla_pro=True) for s in range(4)]
ventana, ultima = pd.concat(recientes[:3]), recientes[3]

candidato = ...
auc_champion = ...
auc_candidato = ...

def decidir(auc_candidato, auc_champion, margen=0.01):
    ...

decision = decidir(auc_candidato, auc_champion)
print(f"Champion {auc_champion:.3f} | candidato {auc_candidato:.3f} -> {decision}")
""",
        "solucion": """
from sklearn.metrics import roc_auc_score

recientes = [reclamos(n=1500, semilla=200 + s, sla_pro=True) for s in range(4)]
ventana, ultima = pd.concat(recientes[:3]), recientes[3]

candidato = nuevo_modelo().fit(ventana[NUM + CAT], ventana["urgente"])
auc_champion = roc_auc_score(ultima["urgente"], champion.predict_proba(ultima[NUM + CAT])[:, 1])
auc_candidato = roc_auc_score(ultima["urgente"], candidato.predict_proba(ultima[NUM + CAT])[:, 1])

def decidir(auc_candidato, auc_champion, margen=0.01):
    return "promover" if auc_candidato > auc_champion + margen else "mantener"

decision = decidir(auc_candidato, auc_champion)
print(f"Champion {auc_champion:.3f} | candidato {auc_candidato:.3f} -> {decision}")
""",
        "comprobacion": """
assert auc_champion < 0.72, "el champion tendría que haber perdido desempeño"
assert auc_candidato > auc_champion + 0.05 and decision == "promover"
assert decidir(0.785, 0.780) == "mantener", "una mejora menor que el margen no alcanza"
assert decidir(0.70, 0.78) == "mantener"
""",
    }),
    ("md", """
En producción, "promover" no es reemplazar el archivo: el candidato se registra como una versión nueva en MLflow, se prueba con **canary** (un 5 % del tráfico) o **en sombra**, y recién después el alias `champion` pasa a apuntar a la versión nueva. Si algo falla, el alias vuelve a la anterior.

## Antes de irte

- Subí `main.py`, `contrato.py`, `requirements.txt` y el `Dockerfile` al repositorio de tu grupo, con el contrato de tu dominio. El `modelo.joblib` **no** va a Git: versionalo con DVC.
- Subí las pruebas y el workflow de CI y verificá en **Actions** que pasen.
- Terminá en casa la sección "En casa": el middleware de registros, `/metrics`, DVC y la decisión de reentrenar.
- **Semana 7: parcial 1** de las unidades 1 a 4. **Semana 8: Entrega 3**, con la API en Docker, pruebas, CI, versionado, registros y métricas.
"""),
]
