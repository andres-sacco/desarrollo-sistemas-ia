TITULO = "Pipelines de datos e ingeniería de características"

DEMO = [
    ("md", """
## 1. Sesgo y varianza con los reclamos de Conecta

En las diapositivas las curvas eran ilustrativas. Acá las calculamos de verdad: un árbol de decisión que predice si un reclamo es urgente, con profundidad máxima de 1 a 15. Para cada profundidad medimos el error en entrenamiento y en validación cruzada.

**Antes de correr, preguntá al curso:** ¿qué profundidad creen que gana? ¿Qué le pasa al error de entrenamiento si el árbol puede crecer sin límite?
"""),
    ("code", """
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import validation_curve
from sklearn.tree import DecisionTreeClassifier

def reclamos(n=5000, semilla=42):
    rng = np.random.default_rng(semilla)
    df = pd.DataFrame({
        "tipo": rng.choice(["corte", "lentitud", "factura"], n),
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

profundidades = list(range(1, 16))
tr, va = validation_curve(DecisionTreeClassifier(random_state=0), X, y,
                          param_name="max_depth", param_range=profundidades, cv=5)
error_tr, error_va = 100 * (1 - tr.mean(axis=1)), 100 * (1 - va.mean(axis=1))

plt.figure(figsize=(7, 3.2))
plt.plot(profundidades, error_tr, marker="o", label="Entrenamiento")
plt.plot(profundidades, error_va, marker="o", label="Validación")
mejor = profundidades[int(np.argmin(error_va))]
plt.axvline(mejor, color="gray", linestyle="--")
plt.xlabel("Profundidad máxima del árbol"); plt.ylabel("Error (%)")
plt.title(f"El mínimo de validación está en profundidad {mejor}")
plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- A la izquierda los dos errores son altos y parecidos: **sesgo alto**, el árbol es demasiado simple.
- A la derecha el error de entrenamiento sigue bajando y el de validación sube: **varianza alta**, el árbol empieza a memorizar. Con profundidad sin límite, el error de entrenamiento llegaría casi a cero.
- El error de validación nunca llega a cero: las etiquetas tienen ruido. Ningún modelo le gana a ese piso.
- La profundidad es un hiperparámetro: la elegimos mirando validación, nunca entrenamiento.
"""),
    ("md", """
## 2. Una fuga que convierte ruido en un modelo excelente

Conecta quiere usar las palabras del texto del reclamo. Tenemos 200 reclamos y 5.000 palabras posibles. Para que el ejemplo sea claro, **la etiqueta es pura moneda al aire**: ninguna palabra sirve para predecir nada. El AUC honesto tendría que dar cerca de 0,5.

Seleccionamos las 20 palabras más asociadas con la urgencia y después validamos. Lo hacemos de dos formas: seleccionando con todos los datos antes de validar, o seleccionando dentro del pipeline.
"""),
    ("code", """
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(1)
X_palabras = rng.normal(size=(200, 5000))     # 5.000 "palabras" sin ninguna relación con y
y_azar = rng.integers(0, 2, 200)              # urgencia al azar

# Con fuga: la selección mira las etiquetas de TODOS los reclamos, incluidos los de prueba
elegidas = SelectKBest(f_classif, k=20).fit(X_palabras, y_azar)
auc_fuga = cross_val_score(LogisticRegression(), elegidas.transform(X_palabras), y_azar,
                           cv=5, scoring="roc_auc")

# Sin fuga: la selección se ajusta dentro de cada fold
pipe = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
auc_ok = cross_val_score(pipe, X_palabras, y_azar, cv=5, scoring="roc_auc")

print(f"Selección con todos los datos: AUC {auc_fuga.mean():.3f}")
print(f"Selección dentro del pipeline: AUC {auc_ok.mean():.3f}")
"""),
    ("md", """
**Para comentar en clase:**

- Con fuga, un modelo entrenado con ruido parece excelente. Nadie lo detecta mirando el código: no hay ningún error.
- Entre 5.000 columnas al azar, siempre hay 20 que *por casualidad* coinciden con las etiquetas. La selección las encontró usando también las etiquetas de prueba.
- En el laboratorio vamos a ver que escalar o imputar afuera casi no cambia el AUC. Con selección de variables o *target encoding*, en cambio, la diferencia es enorme. La regla es la misma para todo: **cualquier `fit` va dentro del pipeline**.
"""),
    ("md", """
## 3. El mismo cliente en entrenamiento y en prueba

Un cliente reclama muchas veces. Algunos clientes reclaman siempre por cosas urgentes y otros nunca, y eso no depende de nada que tengamos en los datos. Pero la antigüedad y el consumo de un cliente son casi únicos: funcionan como una huella digital.

**Preguntá al curso:** si partimos al azar, ¿qué aprende un bosque aleatorio?
"""),
    ("code", """
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold, KFold

rng = np.random.default_rng(1)
n_clientes = 600
clientes = pd.DataFrame({
    "antiguedad_meses": rng.integers(1, 120, n_clientes),
    "consumo_gb": rng.gamma(2, 50, n_clientes).round(1),
    "propension": rng.normal(0, 1.5, n_clientes),     # oculta: no la vemos
})
fila = rng.integers(0, n_clientes, 4000)               # 4.000 reclamos de 600 clientes
d = clientes.iloc[fila].reset_index(names="cliente")
d["red_degradada"] = rng.integers(0, 2, len(d))
z = d["propension"] + 1.0 * d["red_degradada"] - 0.5
d["urgente"] = (rng.random(len(d)) < 1 / (1 + np.exp(-z))).astype(int)

Xc, yc = d[["antiguedad_meses", "consumo_gb", "red_degradada"]], d["urgente"]
bosque = RandomForestClassifier(n_estimators=100, random_state=0, n_jobs=-1)
azar = cross_val_score(bosque, Xc, yc, cv=KFold(5, shuffle=True, random_state=0), scoring="roc_auc")
grupos = cross_val_score(bosque, Xc, yc, cv=GroupKFold(5), groups=d["cliente"], scoring="roc_auc")
print(f"Partición al azar:        AUC {azar.mean():.3f}")
print(f"Partición por cliente:    AUC {grupos.mean():.3f}")
"""),
    ("md", """
**Para comentar en clase:**

- Con partición al azar, el bosque reconoce al cliente por su antigüedad y su consumo, y recuerda si sus reclamos anteriores fueron urgentes. En prueba vuelve a ver a los mismos clientes.
- Con `GroupKFold`, cada cliente cae entero en entrenamiento o en prueba. Ese es el escenario real: el modelo tiene que funcionar con clientes que no vio.
- Lo mismo pasa con el tiempo: si los datos tienen fechas, se valida con meses posteriores al entrenamiento (`TimeSeriesSplit`).
- Pregunta para cerrar: ¿en el TP de cada grupo, cuál es la unidad que no puede quedar repartida entre entrenamiento y prueba?
"""),
]

GUIA = [
    ("md", """
En este laboratorio armamos el pipeline del modelo de prioridad de Conecta con scikit-learn: imputación, codificación y escalado dentro de un `ColumnTransformer`. Después hacemos trampa a propósito, dos veces, y medimos cuánto engaña cada fuga.

Los datos son sintéticos, con la forma de los reclamos de Conecta. La semilla es fija para que todos vean los mismos números. Corré esta celda primero.
"""),
    ("code", """
import numpy as np
import pandas as pd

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

# Faltantes, como en los datos reales
df.loc[rng.random(n) < 0.10, "antiguedad_meses"] = np.nan
df.loc[rng.random(n) < 0.05, "zona"] = np.nan

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]
X, y = df[NUM + CAT], df["urgente"]
print(df.head())
print(f"Proporción de urgentes: {y.mean():.2f}")
print(df.isna().mean().round(3))
"""),
    ("ejercicio", {
        "consigna": """
Escribí la función `preprocesador`, que devuelve un `ColumnTransformer` con dos ramas:

- `"num"`: para las columnas `num`, imputar con la **mediana** y después escalar con `StandardScaler`.
- `"cat"`: para las columnas `cat`, imputar con el valor **más frecuente** y después codificar con `OneHotEncoder(handle_unknown="ignore")`.

Usá `make_pipeline` para encadenar los pasos de cada rama. `handle_unknown="ignore"` evita un error cuando en producción aparece una zona que no estaba en el entrenamiento.
""",
        "inicio": """
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def preprocesador(num=NUM, cat=CAT):
    numericas = ...
    categoricas = ...
    return ColumnTransformer([("num", numericas, num),
                              ("cat", categoricas, cat)])

matriz = preprocesador().fit_transform(X)
print(matriz.shape)
""",
        "solucion": """
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def preprocesador(num=NUM, cat=CAT):
    numericas = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    categoricas = make_pipeline(SimpleImputer(strategy="most_frequent"),
                                OneHotEncoder(handle_unknown="ignore"))
    return ColumnTransformer([("num", numericas, num),
                              ("cat", categoricas, cat)])

matriz = preprocesador().fit_transform(X)
print(matriz.shape)
""",
        "comprobacion": """
assert matriz.shape == (5000, 13), "3 numéricas + 3 tipos + 3 planes + 4 zonas = 13 columnas"
assert not np.isnan(np.asarray(matriz, dtype=float)).any(), "no tienen que quedar faltantes"
assert abs(np.asarray(matriz)[:, 0].mean()) < 1e-6, "las numéricas tienen que quedar con media 0"
nueva = X.head(1).assign(zona="isla")
assert preprocesador().fit(X).transform(nueva).shape[1] == 13, "una zona nueva no debe romper el pipeline"
""",
    }),
    ("ejercicio", {
        "consigna": """
Armá el pipeline completo: el preprocesador seguido de una `LogisticRegression(max_iter=1000)`. Validalo con `cross_val_score`, 5 folds y `scoring="roc_auc"`. Guardá los cinco AUC en `auc_sin_fuga`.

Como el modelo va dentro del pipeline, `cross_val_score` reajusta las medianas, las medias y las categorías en cada fold, solo con el entrenamiento de ese fold.
""",
        "inicio": """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

modelo = ...
auc_sin_fuga = ...
print(f"Sin fuga: AUC {auc_sin_fuga.mean():.3f} ± {auc_sin_fuga.std():.3f}")
""",
        "solucion": """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

modelo = make_pipeline(preprocesador(), LogisticRegression(max_iter=1000))
auc_sin_fuga = cross_val_score(modelo, X, y, cv=5, scoring="roc_auc")
print(f"Sin fuga: AUC {auc_sin_fuga.mean():.3f} ± {auc_sin_fuga.std():.3f}")
""",
        "comprobacion": """
assert len(auc_sin_fuga) == 5
assert 0.75 < auc_sin_fuga.mean() < 0.80, f"se esperaba cerca de 0,777 y dio {auc_sin_fuga.mean():.3f}"
assert modelo.steps[-1][0] == "logisticregression", "el modelo tiene que ser el último paso del pipeline"
""",
    }),
    ("md", """
## Dos fugas a propósito

Antes de seguir, anotá tu apuesta: ¿cuál de estas dos fugas infla más el AUC?

- **Fuga 1:** preprocesar todo el conjunto y después validar solo el modelo.
- **Fuga 2:** agregar las horas que tardó en resolverse el reclamo, un dato que existe recién después de atenderlo.
"""),
    ("ejercicio", {
        "consigna": "**Fuga 1.** Ajustá el preprocesador con **todo** `X` (`fit_transform`) y validá solo la regresión logística sobre la matriz resultante, con los mismos parámetros que antes. Guardá los AUC en `auc_fuga1`. ¿Qué folds ve el preprocesador al calcular la mediana?",
        "inicio": """
X_todo = ...           # preprocesar TODO el conjunto antes de validar
auc_fuga1 = ...
print(f"Preprocesado afuera: AUC {auc_fuga1.mean():.3f}")
""",
        "solucion": """
X_todo = preprocesador().fit_transform(X)           # ve los folds de prueba
auc_fuga1 = cross_val_score(LogisticRegression(max_iter=1000), X_todo, y, cv=5, scoring="roc_auc")
print(f"Preprocesado afuera: AUC {auc_fuga1.mean():.3f}")
""",
        "comprobacion": """
assert len(auc_fuga1) == 5
assert abs(auc_fuga1.mean() - auc_sin_fuga.mean()) < 0.01, "con imputar y escalar, la diferencia es casi nula"
""",
    }),
    ("md", """
Acá casi no cambia: la mediana y la media de 5.000 reclamos son casi iguales con o sin un fold. **Igual es un error**: con selección de variables o *target encoding*, preprocesar afuera infla mucho el resultado (lo vimos en la demo de la clase), y en producción el servicio tiene que aplicar exactamente lo que se ajustó en el entrenamiento.
"""),
    ("ejercicio", {
        "consigna": """
**Fuga 2.** Agregá a `df` la columna `horas_resolucion`: los reclamos urgentes se resuelven más rápido. Ya está escrita la forma de generarla. Armá un pipeline con `preprocesador(num2)`, donde `num2` agrega esa columna a `NUM`, validalo igual que antes y guardá los AUC en `auc_fuga2`.
""",
        "inicio": """
rng = np.random.default_rng(0)
df["horas_resolucion"] = np.where(df["urgente"] == 1,
                                  rng.gamma(2, 3, len(df)),
                                  rng.gamma(2, 12, len(df)))
num2 = ...
modelo2 = ...
auc_fuga2 = ...
print(f"Con horas_resolucion: AUC {auc_fuga2.mean():.3f}")
""",
        "solucion": """
rng = np.random.default_rng(0)
df["horas_resolucion"] = np.where(df["urgente"] == 1,
                                  rng.gamma(2, 3, len(df)),
                                  rng.gamma(2, 12, len(df)))
num2 = NUM + ["horas_resolucion"]
modelo2 = make_pipeline(preprocesador(num2), LogisticRegression(max_iter=1000))
auc_fuga2 = cross_val_score(modelo2, df[num2 + CAT], y, cv=5, scoring="roc_auc")
print(f"Con horas_resolucion: AUC {auc_fuga2.mean():.3f}")
""",
        "comprobacion": """
assert "horas_resolucion" in num2
assert auc_fuga2.mean() > auc_sin_fuga.mean() + 0.1, "la variable del futuro tendría que inflar mucho el AUC"
print(f"Sin fuga {auc_sin_fuga.mean():.3f} | afuera {auc_fuga1.mean():.3f} | futuro {auc_fuga2.mean():.3f}")
""",
    }),
    ("md", """
El 0,93 es de un modelo que **no existe**: cuando entra un reclamo, nadie sabe cuántas horas va a tardar. En producción, ese modelo rendiría mucho peor que el honesto, y no daría ningún error visible.
"""),
    ("ejercicio", {
        "consigna": """
Revisá cada variable candidata con la pregunta clave: **¿el sistema tendría este dato en el instante de la predicción?** Completá el diccionario con `True` si el dato existe cuando entra el reclamo y `False` si se conoce después. Después armá la lista `permitidas` con las que se pueden usar.
""",
        "inicio": """
existe_al_predecir = {
    "tipo": True,
    "plan": ...,
    "zona": ...,
    "antiguedad_meses": ...,
    "reclamos_previos": ...,
    "red_degradada": ...,
    "horas_resolucion": ...,
    "tecnico_asignado": ...,
    "encuesta_satisfaccion": ...,
    "cortes_activos_en_zona": ...,
}
permitidas = ...
print(permitidas)
""",
        "solucion": """
existe_al_predecir = {
    "tipo": True,
    "plan": True,
    "zona": True,
    "antiguedad_meses": True,
    "reclamos_previos": True,              # reclamos anteriores a este
    "red_degradada": True,                 # estado de la red al momento del reclamo
    "horas_resolucion": False,             # se conoce al cerrar el reclamo
    "tecnico_asignado": False,             # se asigna después de priorizar
    "encuesta_satisfaccion": False,        # llega días después
    "cortes_activos_en_zona": True,        # lo informa el monitoreo de la red
}
permitidas = [v for v, ok in existe_al_predecir.items() if ok]
print(permitidas)
""",
        "comprobacion": """
assert ... not in existe_al_predecir.values(), "completá todas las variables"
assert set(permitidas) == {"tipo", "plan", "zona", "antiguedad_meses", "reclamos_previos",
                           "red_degradada", "cortes_activos_en_zona"}, "revisá cuándo se conoce cada dato"
""",
    }),
    ("ejercicio", {
        "consigna": """
Para la Entrega 2 hace falta una partición de prueba separada **antes** de explorar y un modelo de referencia que marque el piso.

1. Separá el 20 % de los datos para prueba con `train_test_split`, estratificando por `y` y con `random_state=42`.
2. Validá con 5 folds, solo sobre el entrenamiento, una referencia `DummyClassifier(strategy="prior")` dentro del mismo pipeline, y el modelo de regresión logística.
3. Recién al final, entrená el modelo con todo el entrenamiento y medí el AUC **una sola vez** en prueba.
""",
        "inicio": """
from sklearn.dummy import DummyClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

X_tr, X_te, y_tr, y_te = ...
referencia = make_pipeline(preprocesador(), DummyClassifier(strategy="prior"))
auc_ref = ...
auc_modelo = ...
modelo_final = ...
auc_prueba = ...
print(f"Referencia {auc_ref.mean():.3f} | modelo {auc_modelo.mean():.3f} | prueba {auc_prueba:.3f}")
""",
        "solucion": """
from sklearn.dummy import DummyClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
referencia = make_pipeline(preprocesador(), DummyClassifier(strategy="prior"))
auc_ref = cross_val_score(referencia, X_tr, y_tr, cv=5, scoring="roc_auc")
auc_modelo = cross_val_score(make_pipeline(preprocesador(), LogisticRegression(max_iter=1000)),
                             X_tr, y_tr, cv=5, scoring="roc_auc")
modelo_final = make_pipeline(preprocesador(), LogisticRegression(max_iter=1000)).fit(X_tr, y_tr)
auc_prueba = roc_auc_score(y_te, modelo_final.predict_proba(X_te)[:, 1])
print(f"Referencia {auc_ref.mean():.3f} | modelo {auc_modelo.mean():.3f} | prueba {auc_prueba:.3f}")
""",
        "comprobacion": """
assert len(X_te) == 1000 and abs(y_te.mean() - y.mean()) < 0.01, "prueba: 20 % y estratificada"
assert abs(auc_ref.mean() - 0.5) < 1e-9, "la referencia predice siempre la tasa base: AUC 0,5"
assert auc_modelo.mean() > 0.74 and abs(auc_prueba - auc_modelo.mean()) < 0.05
""",
    }),
]
