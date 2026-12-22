TITULO = "Selección de modelos, deep learning y experimentos reproducibles"

DEMO = [
    ("md", """
## 1. Grilla, búsqueda aleatoria y Optuna con el mismo presupuesto

Ajustamos un boosting por histogramas para el modelo de prioridad de Conecta. Tiene dos hiperparámetros: la tasa de aprendizaje, que importa mucho, y la regularización L2, que acá casi no importa. Tenemos presupuesto para **16 entrenamientos** con validación cruzada.

- **Grilla:** 4 valores de cada uno, 4 × 4 = 16.
- **Aleatoria:** 16 combinaciones al azar.
- **Optuna (TPE):** 16 pruebas, cada una propuesta a partir de las anteriores.

**Antes de correr, preguntá al curso:** con la grilla, ¿cuántas tasas de aprendizaje distintas llegamos a probar?
"""),
    ("code", """
import warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import optuna
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_score

optuna.logging.set_verbosity(optuna.logging.WARNING)

def reclamos(n=3000, semilla=42):
    rng = np.random.default_rng(semilla)
    df = pd.DataFrame({
        "tipo": rng.choice(["corte", "lentitud", "factura"], n),
        "plan": rng.choice(["basico", "hogar", "pro"], n),
        "antiguedad_meses": rng.integers(1, 120, n).astype(float),
        "reclamos_previos": rng.poisson(1.5, n),
        "red_degradada": rng.integers(0, 2, n),
    })
    z = (1.6 * (df["tipo"] == "corte") + 0.5 * df["reclamos_previos"]
         + 1.2 * df["red_degradada"] - 0.01 * df["antiguedad_meses"] - 1.6)
    df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return df

df = reclamos()
X = pd.get_dummies(df.drop(columns="urgente"), dtype=float)
y = df["urgente"]

def auc(tasa, l2):
    m = HistGradientBoostingClassifier(learning_rate=tasa, l2_regularization=l2, max_iter=100, random_state=0)
    return cross_val_score(m, X, y, cv=3, scoring="roc_auc").mean()

# Grilla: 4 x 4
grilla = [(t, l) for t in [0.003, 0.03, 0.3, 3.0] for l in [0.0, 3.0, 6.0, 9.0]]
# Aleatoria: 16 combinaciones, tasa en escala logarítmica
rng = np.random.default_rng(0)
aleatoria = list(zip(10 ** rng.uniform(-3, 0.5, 16), rng.uniform(0, 10, 16)))
pruebas = {"Grilla": [(t, l, auc(t, l)) for t, l in grilla],
           "Aleatoria": [(t, l, auc(t, l)) for t, l in aleatoria]}

# Optuna: cada prueba usa lo aprendido en las anteriores
def objetivo(trial):
    return auc(trial.suggest_float("tasa", 1e-3, 3.0, log=True), trial.suggest_float("l2", 0.0, 10.0))
estudio = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=0, n_startup_trials=5))
estudio.optimize(objetivo, n_trials=16)    # 5 pruebas al azar y 11 guiadas
pruebas["Optuna"] = [(t.params["tasa"], t.params["l2"], t.value) for t in estudio.trials]

for nombre, p in pruebas.items():
    print(f"{nombre:10s} mejor AUC {max(a for _, _, a in p):.3f} | tasas distintas probadas: {len({round(t, 6) for t, _, _ in p})}")
"""),
    ("code", """
fig, ejes = plt.subplots(1, 3, figsize=(11, 3.3), sharey=True)
for ax, (nombre, p) in zip(ejes, pruebas.items()):
    t, l, a = map(np.array, zip(*p))
    sc = ax.scatter(t, l, c=a, cmap="viridis", vmin=0.70, vmax=0.79, s=60)
    ax.set_xscale("log"); ax.set_xlabel("Tasa de aprendizaje")
    ax.set_title(f"{nombre}: mejor {a.max():.3f}")
ejes[0].set_ylabel("Regularización L2")
fig.colorbar(sc, ax=ejes, label="AUC")
plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- La grilla gasta 16 entrenamientos y prueba solo **4** tasas de aprendizaje: repite cada una con cuatro valores de L2 que casi no cambian nada (mirá las columnas de puntos del mismo color).
- Las tres llegan a un AUC parecido porque uno de los cuatro valores de la grilla cayó cerca del óptimo. Fue suerte: si la tasa buena hubiera quedado entre dos valores de la grilla, no la encontraba.
- La búsqueda aleatoria prueba 16 tasas distintas con el mismo costo. Cuando pocos hiperparámetros importan, y casi siempre es así, explora mejor.
- Optuna arranca con 5 pruebas al azar y después propone cerca de las mejores: fijate cómo se amontonan los puntos en la zona buena. Conviene cuando cada entrenamiento es caro.
- Con cuatro hiperparámetros y cinco valores, la grilla serían 625 combinaciones.
"""),
    ("md", """
## 2. ¿Cuánto vale una diferencia de AUC?

El AUC de validación cruzada depende de cómo cayeron los folds. Repetimos la validación cruzada de 5 folds **10 veces**, con particiones distintas, para una regresión logística y para el boosting. Son 50 AUC por modelo.

**Preguntá al curso:** si en una sola corrida un modelo gana por 0,01, ¿es mejor?
"""),
    ("code", """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold

cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=0)
boosting_ajustado = HistGradientBoostingClassifier(learning_rate=0.05, max_depth=2, random_state=0)
logistica = cross_val_score(LogisticRegression(max_iter=1000), X, y, cv=cv, scoring="roc_auc")
boosting = cross_val_score(boosting_ajustado, X, y, cv=cv, scoring="roc_auc")

diferencia = logistica.reshape(10, 5).mean(axis=1) - boosting.reshape(10, 5).mean(axis=1)
print(f"Logística AUC {logistica.mean():.3f} ± {logistica.std():.3f}")
print(f"Boosting  AUC {boosting.mean():.3f} ± {boosting.std():.3f}")
print(f"Con los mismos folds, la logística gana en {(diferencia > 0).sum()} de 10 repeticiones")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3))
a1.boxplot([logistica, boosting], tick_labels=["Logística", "Boosting"], orientation="horizontal")
a1.set_xlabel("AUC de cada fold (50 por modelo)"); a1.set_title("Cada modelo por separado")
a2.bar(range(1, 11), diferencia, color="#0f6fc6"); a2.axhline(0, color="gray")
a2.set_xlabel("Repetición"); a2.set_ylabel("AUC logística − boosting")
a2.set_title("Los dos modelos, con los mismos folds")
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- A la izquierda, las cajas se superponen casi por completo: el desvío entre folds (casi 0,02) es mayor que la diferencia entre los modelos. Mirando solo media y desvío, parece un empate.
- A la derecha, comparando fold contra fold, la logística gana en todas las repeticiones: la diferencia es chica pero consistente. Por eso todos los candidatos se validan **con los mismos folds**.
- ¿Vale la pena el boosting? Acá no: la logística es mejor, más simple, más rápida y más fácil de explicar. Los datos de Conecta se generaron con una regla logística, así que no sorprende.
- Volvé a la pregunta de la clase: A con 0,81 ± 0,04 y B con 0,80 ± 0,01. Con esos dos números solos no alcanza para decidir.
"""),
    ("md", """
## 3. Sin semilla no hay experimento

Entrenamos dos veces el mismo bosque aleatorio, con los mismos datos y los mismos folds. Primero sin fijar `random_state`, después fijándolo.
"""),
    ("code", """
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold

folds = StratifiedKFold(5, shuffle=True, random_state=42)
for semilla in [None, None, 42, 42]:
    bosque = RandomForestClassifier(n_estimators=50, max_depth=8, random_state=semilla, n_jobs=-1)
    a = cross_val_score(bosque, X, y, cv=folds, scoring="roc_auc").mean()
    print(f"random_state={str(semilla):5s} AUC {a:.6f}")
"""),
    ("md", """
**Para comentar en clase:** sin semilla, cada corrida da un número distinto y nadie puede reproducir el resultado del informe. Con semilla, el número es el mismo. Pero la semilla es solo la primera letra: también hacen falta el entorno, los datos, el código y el registro del experimento. Eso es lo que hacemos en el laboratorio con MLflow.
"""),
]

GUIA = [
    ("md", """
En este laboratorio comparamos un modelo de referencia y tres candidatos para el modelo de prioridad de Conecta, y registramos cada experimento en **MLflow**: parámetros, métricas y el modelo entrenado. Al final registramos el mejor en el **Model Registry** con el alias `champion`.

MLflow guarda todo en `mlflow.db` (una base SQLite) y en la carpeta `mlruns/`, en el directorio de trabajo. Para ver la interfaz, abrí una terminal en esa carpeta y corré:

```
mlflow ui
```

Después entrá a `http://localhost:5000`. Corré primero esta celda: arma los datos y el preprocesador de la primera parte.
"""),
    ("code", """
import os
import logging
import warnings
os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "1"
warnings.filterwarnings("ignore")

import mlflow
logging.getLogger("mlflow").setLevel(logging.ERROR)     # menos mensajes en la salida
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(42)
n = 5000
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
df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
df.loc[rng.random(n) < 0.10, "antiguedad_meses"] = np.nan
df.loc[rng.random(n) < 0.05, "zona"] = np.nan

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]

def preprocesador(num=NUM, cat=CAT):
    numericas = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    categoricas = make_pipeline(SimpleImputer(strategy="most_frequent"),
                                OneHotEncoder(handle_unknown="ignore"))
    return ColumnTransformer([("num", numericas, num), ("cat", categoricas, cat)])

X, y = df[NUM + CAT], df["urgente"]
print("MLflow", mlflow.__version__, "| seguimiento en", mlflow.get_tracking_uri())
"""),
    ("ejercicio", {
        "consigna": """
Definí el diccionario `CANDIDATOS` con cuatro modelos:

| Nombre | Modelo |
| --- | --- |
| `referencia` | `DummyClassifier(strategy="prior")`: predice la tasa base |
| `logistica` | `LogisticRegression(max_iter=1000)` |
| `bosque` | `RandomForestClassifier` con 300 árboles, profundidad máxima 8 |
| `boosting` | `GradientBoostingClassifier` con tasa de aprendizaje 0,05 |

Los dos ensambles usan el azar: fijá `random_state=SEMILLA` en los dos.
""",
        "inicio": """
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression

SEMILLA = 42
CANDIDATOS = {
    "referencia": DummyClassifier(strategy="prior"),
    "logistica": ...,
    "bosque": ...,
    "boosting": ...,
}
""",
        "solucion": """
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression

SEMILLA = 42
CANDIDATOS = {
    "referencia": DummyClassifier(strategy="prior"),
    "logistica": LogisticRegression(max_iter=1000),
    "bosque": RandomForestClassifier(n_estimators=300, max_depth=8, random_state=SEMILLA),
    "boosting": GradientBoostingClassifier(learning_rate=0.05, random_state=SEMILLA),
}
""",
        "comprobacion": """
assert list(CANDIDATOS) == ["referencia", "logistica", "bosque", "boosting"]
assert CANDIDATOS["bosque"].n_estimators == 300 and CANDIDATOS["bosque"].max_depth == 8
assert CANDIDATOS["boosting"].learning_rate == 0.05
assert CANDIDATOS["bosque"].random_state == SEMILLA and CANDIDATOS["boosting"].random_state == SEMILLA, "fijá la semilla"
""",
    }),
    ("ejercicio", {
        "consigna": """
Corré **un run de MLflow por candidato**, todos en el experimento `conecta-prioridad` y con los mismos folds. Dentro de cada run:

1. Armá el pipeline `preprocesador()` + candidato y validalo con `cross_val_score` y `scoring="roc_auc"`.
2. Registrá el parámetro `modelo` con el nombre y todos los hiperparámetros con `mlflow.log_params(clf.get_params())`.
3. Registrá las métricas `auc_media` y `auc_desvio`.
4. Entrená el pipeline con todos los datos y guardalo con `mlflow.sklearn.log_model`.

Guardá la URI de cada modelo (`info.model_uri`) en el diccionario `uris`: la vamos a usar para registrar el mejor. Tarda unos 30 segundos.
""",
        "inicio": """
from sklearn.model_selection import StratifiedKFold, cross_val_score

mlflow.set_experiment("conecta-prioridad")
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
uris = {}

for nombre, clf in CANDIDATOS.items():
    with mlflow.start_run(run_name=nombre):
        modelo = make_pipeline(preprocesador(), clf)
        auc = ...
        ...                                   # parámetros
        ...                                   # métricas
        modelo.fit(X, y)
        info = mlflow.sklearn.log_model(modelo, name="modelo",
                                        serialization_format="cloudpickle",
                                        input_example=X.head(3))
        uris[nombre] = info.model_uri
        print(f"{nombre:13s} AUC {auc.mean():.3f} ± {auc.std():.3f}")
""",
        "solucion": """
from sklearn.model_selection import StratifiedKFold, cross_val_score

mlflow.set_experiment("conecta-prioridad")
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
uris = {}

for nombre, clf in CANDIDATOS.items():
    with mlflow.start_run(run_name=nombre):
        modelo = make_pipeline(preprocesador(), clf)
        auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
        mlflow.log_param("modelo", nombre)
        mlflow.log_params(clf.get_params())
        mlflow.log_metric("auc_media", auc.mean())
        mlflow.log_metric("auc_desvio", auc.std())
        modelo.fit(X, y)
        info = mlflow.sklearn.log_model(modelo, name="modelo",
                                        serialization_format="cloudpickle",
                                        input_example=X.head(3))
        uris[nombre] = info.model_uri
        print(f"{nombre:13s} AUC {auc.mean():.3f} ± {auc.std():.3f}")
""",
        "comprobacion": """
runs = mlflow.search_runs(experiment_names=["conecta-prioridad"])
assert set(runs["tags.mlflow.runName"]) >= set(CANDIDATOS), "falta algún run"
assert {"metrics.auc_media", "metrics.auc_desvio", "params.modelo"} <= set(runs.columns)
assert set(uris) == set(CANDIDATOS) and all(u.startswith("models:/") for u in uris.values())
fila = runs[runs["tags.mlflow.runName"] == "bosque"].iloc[0]
assert fila["params.n_estimators"] == "300", "registrá los hiperparámetros con log_params"
""",
    }),
    ("ejercicio", {
        "consigna": """
Compará los runs como lo harías en la interfaz: buscalos con `mlflow.search_runs`, ordenados por `metrics.auc_media` de mayor a menor (`order_by=["metrics.auc_media DESC"]`). Guardá en `tabla` las columnas del nombre del run, la media y el desvío, y en `mejor` el nombre del primero.

Después calculá `diferencia`: cuánto le gana el primero al segundo. ¿Es mayor que el desvío entre folds?
""",
        "inicio": """
runs = mlflow.search_runs(experiment_names=["conecta-prioridad"], order_by=...)
tabla = runs[["tags.mlflow.runName", "metrics.auc_media", "metrics.auc_desvio"]]
print(tabla.to_string(index=False))

mejor = ...
diferencia = ...
print(f"Mejor: {mejor}, le gana al segundo por {diferencia:.3f}")
""",
        "solucion": """
runs = mlflow.search_runs(experiment_names=["conecta-prioridad"], order_by=["metrics.auc_media DESC"])
tabla = runs[["tags.mlflow.runName", "metrics.auc_media", "metrics.auc_desvio"]]
print(tabla.to_string(index=False))

mejor = tabla.iloc[0]["tags.mlflow.runName"]
diferencia = tabla.iloc[0]["metrics.auc_media"] - tabla.iloc[1]["metrics.auc_media"]
print(f"Mejor: {mejor}, le gana al segundo por {diferencia:.3f}")
""",
        "comprobacion": """
assert tabla["metrics.auc_media"].is_monotonic_decreasing, "ordená de mayor a menor"
assert mejor in ("logistica", "boosting", "bosque") and mejor != "referencia"
assert 0 <= diferencia < 0.02, "la diferencia entre los mejores es chica"
assert abs(runs.loc[runs["tags.mlflow.runName"] == "referencia", "metrics.auc_media"].iloc[0] - 0.5) < 1e-9
""",
    }),
    ("md", """
La diferencia entre los dos mejores es mucho menor que el desvío entre folds: mirando solo estos números, no hay un ganador claro. En ese caso conviene elegir el más simple, y acá la regresión logística es además la que tiene la media más alta. En la Entrega 2, justificá la elección con la media **y** el desvío, no solo con la media.
"""),
    ("ejercicio", {
        "consigna": """
Probá la búsqueda bayesiana con **Optuna** sobre un candidato nuevo: `HistGradientBoostingClassifier`. Escribí la función `objetivo(trial)`, que:

1. sugiere `learning_rate` entre 0,01 y 0,5 en escala logarítmica (`trial.suggest_float(..., log=True)`),
2. sugiere `max_depth` entero entre 2 y 8 (`trial.suggest_int`),
3. devuelve el AUC medio del pipeline completo, con `cv=3` para que sea rápido.

Corré 10 pruebas y registrá el resultado en un run de MLflow llamado `optuna`, con los mejores parámetros y la métrica `auc_media`.
""",
        "inicio": """
import optuna
from sklearn.ensemble import HistGradientBoostingClassifier
optuna.logging.set_verbosity(optuna.logging.WARNING)

def objetivo(trial):
    clf = HistGradientBoostingClassifier(
        learning_rate=...,
        max_depth=...,
        random_state=SEMILLA)
    return ...

estudio = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=SEMILLA))
estudio.optimize(objetivo, n_trials=10)

with mlflow.start_run(run_name="optuna"):
    ...
print(estudio.best_params, round(estudio.best_value, 3))
""",
        "solucion": """
import optuna
from sklearn.ensemble import HistGradientBoostingClassifier
optuna.logging.set_verbosity(optuna.logging.WARNING)

def objetivo(trial):
    clf = HistGradientBoostingClassifier(
        learning_rate=trial.suggest_float("learning_rate", 0.01, 0.5, log=True),
        max_depth=trial.suggest_int("max_depth", 2, 8),
        random_state=SEMILLA)
    return cross_val_score(make_pipeline(preprocesador(), clf), X, y, cv=3, scoring="roc_auc").mean()

estudio = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=SEMILLA))
estudio.optimize(objetivo, n_trials=10)

with mlflow.start_run(run_name="optuna"):
    mlflow.log_param("modelo", "boosting_histogramas")
    mlflow.log_params(estudio.best_params)
    mlflow.log_metric("auc_media", estudio.best_value)
print(estudio.best_params, round(estudio.best_value, 3))
""",
        "comprobacion": """
assert len(estudio.trials) == 10
assert set(estudio.best_params) == {"learning_rate", "max_depth"}
assert 0.01 <= estudio.best_params["learning_rate"] <= 0.5 and 2 <= estudio.best_params["max_depth"] <= 8
assert estudio.best_value > 0.74
r = mlflow.search_runs(experiment_names=["conecta-prioridad"], filter_string="tags.mlflow.runName = 'optuna'")
assert len(r) >= 1 and "params.learning_rate" in r.columns, "registrá los mejores parámetros en el run optuna"
""",
    }),
    ("ejercicio", {
        "consigna": """
Registrá el modelo elegido en el **Model Registry** con el nombre `conecta-prioridad` y apuntale el alias `champion`. Así, el servicio de la clase que viene va a pedir `models:/conecta-prioridad@champion` y no un archivo suelto.

1. `mlflow.register_model(uris[mejor], "conecta-prioridad")` devuelve la versión creada.
2. Con `MlflowClient().set_registered_model_alias(...)`, apuntá `champion` a esa versión.
3. Cargá el modelo por el alias con `mlflow.sklearn.load_model` y calculá la probabilidad de urgencia del reclamo de ejemplo.
""",
        "inicio": """
from mlflow import MlflowClient

version = ...
cliente = MlflowClient()
...                                           # alias champion
champion = mlflow.sklearn.load_model(...)

reclamo = pd.DataFrame([{"antiguedad_meses": 14.0, "reclamos_previos": 3, "red_degradada": 1,
                         "tipo": "corte", "plan": "hogar", "zona": "sur"}])
prob = champion.predict_proba(reclamo)[0, 1]
print(f"Versión {version.version} | probabilidad de urgencia {prob:.3f}")
""",
        "solucion": """
from mlflow import MlflowClient

version = mlflow.register_model(uris[mejor], "conecta-prioridad")
cliente = MlflowClient()
cliente.set_registered_model_alias("conecta-prioridad", "champion", version.version)
champion = mlflow.sklearn.load_model("models:/conecta-prioridad@champion")

reclamo = pd.DataFrame([{"antiguedad_meses": 14.0, "reclamos_previos": 3, "red_degradada": 1,
                         "tipo": "corte", "plan": "hogar", "zona": "sur"}])
prob = champion.predict_proba(reclamo)[0, 1]
print(f"Versión {version.version} | probabilidad de urgencia {prob:.3f}")
""",
        "comprobacion": """
alias = cliente.get_model_version_by_alias("conecta-prioridad", "champion")
assert alias.version == version.version, "el alias champion tiene que apuntar a la versión nueva"
assert 0.8 < prob < 1, "un corte con red degradada y tres reclamos previos es urgente"
""",
    }),
    ("ejercicio", {
        "consigna": """
Una semilla no alcanza para reproducir un experimento. Agregá al run del modelo elegido tres etiquetas (*tags*) con `cliente.set_tag(run_id, clave, valor)`:

- `sklearn`: la versión de scikit-learn,
- `python`: la versión de Python (`platform.python_version()`),
- `datos_md5`: un hash de los datos. Usá `pd.util.hash_pandas_object(df)` y `hashlib.md5`.

Después verificá la reproducibilidad: repetí la validación cruzada del modelo elegido y compará con la métrica guardada en MLflow.
""",
        "inicio": """
import hashlib
import platform
import sklearn

run_id = runs.loc[runs["tags.mlflow.runName"] == mejor, "run_id"].iloc[0]
huella = ...
...                                           # las tres etiquetas

auc_otra_vez = cross_val_score(make_pipeline(preprocesador(), CANDIDATOS[mejor]), X, y, cv=cv,
                               scoring="roc_auc").mean()
auc_guardado = cliente.get_run(run_id).data.metrics["auc_media"]
print(huella, auc_otra_vez, auc_guardado)
""",
        "solucion": """
import hashlib
import platform
import sklearn

run_id = runs.loc[runs["tags.mlflow.runName"] == mejor, "run_id"].iloc[0]
huella = hashlib.md5(pd.util.hash_pandas_object(df, index=True).values.tobytes()).hexdigest()
cliente.set_tag(run_id, "sklearn", sklearn.__version__)
cliente.set_tag(run_id, "python", platform.python_version())
cliente.set_tag(run_id, "datos_md5", huella)

auc_otra_vez = cross_val_score(make_pipeline(preprocesador(), CANDIDATOS[mejor]), X, y, cv=cv,
                               scoring="roc_auc").mean()
auc_guardado = cliente.get_run(run_id).data.metrics["auc_media"]
print(huella, auc_otra_vez, auc_guardado)
""",
        "comprobacion": """
etiquetas = cliente.get_run(run_id).data.tags
assert etiquetas["sklearn"] == sklearn.__version__ and etiquetas["python"] == platform.python_version()
assert len(etiquetas["datos_md5"]) == 32
assert abs(auc_otra_vez - auc_guardado) < 1e-9, "con la misma semilla y los mismos folds, el AUC es idéntico"
""",
    }),
    ("md", """
## Antes de irte

- Corré `mlflow ui` en la carpeta del notebook y ordená los runs por `auc_media`. Abrí un run y mirá los parámetros, las métricas y el modelo guardado.
- Pasá el pipeline a `src/pipeline.py` en el repositorio de tu grupo, con los datos de tu dominio, y revisá cada variable con la pregunta del ejercicio 5 de la primera parte. Dejá la respuesta en `docs/`.
- Pasá los candidatos y los experimentos al repositorio de tu grupo (`src/candidatos.py` y `src/experimentos.py`), con los datos de tu dominio.
- **Entrega 2, la semana que viene:** conocimiento, pipeline sin fuga, referencia, al menos tres candidatos comparados en MLflow y un informe corto que justifique la elección.
"""),
]
