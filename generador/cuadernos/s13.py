TITULO = "Métricas, validación y diseño de experimentos"

DEMO = [
    ("md", """
## 1. Mismo modelo, otra prevalencia: ROC-AUC no se mueve, PR-AUC sí

Tomamos un modelo de prioridad que separa siempre igual a urgentes de no urgentes: el puntaje de los urgentes es, en promedio, 1,5 desvíos más alto. Lo único que cambiamos es qué proporción de los reclamos son urgentes: 50 %, 8 % (como Conecta) y 1 %.

**Antes de correr, preguntá al curso:** ¿qué le va a pasar a cada curva?
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import (average_precision_score, precision_recall_curve,
                             roc_auc_score, roc_curve)

rng = np.random.default_rng(0)
fig, (ax_roc, ax_pr) = plt.subplots(1, 2, figsize=(10, 4))
for prevalencia, color in [(0.50, "#9bb"), (0.08, "#0f6fc6"), (0.01, "#c60")]:
    y = (rng.random(20_000) < prevalencia).astype(int)
    puntaje = rng.normal(1.5 * y, 1)                 # el modelo no cambia
    fpr, tpr, _ = roc_curve(y, puntaje)
    prec, rec, _ = precision_recall_curve(y, puntaje)
    roc, ap = roc_auc_score(y, puntaje), average_precision_score(y, puntaje)
    ax_roc.plot(fpr, tpr, color=color, label=f"{prevalencia:.0%} urgentes: AUC {roc:.2f}")
    ax_pr.plot(rec, prec, color=color, label=f"{prevalencia:.0%} urgentes: AP {ap:.2f}")
    ax_pr.axhline(prevalencia, color=color, linestyle=":")
    print(f"prevalencia {prevalencia:4.0%} | ROC-AUC {roc:.3f} | PR-AUC {ap:.3f} | azar en PR {prevalencia:.2f}")
ax_roc.plot([0, 1], [0, 1], color="gray", linestyle="--")
ax_roc.set(xlabel="Tasa de falsos positivos", ylabel="Tasa de verdaderos positivos", title="ROC")
ax_pr.set(xlabel="Exhaustividad", ylabel="Precisión", title="Precisión-exhaustividad")
ax_roc.legend(fontsize=8); ax_pr.legend(fontsize=8); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- Las tres curvas ROC se superponen: la tasa de falsos positivos se calcula sobre los negativos, y no le importa cuántos haya.
- La curva PR se desploma con 1 % de urgentes: con miles de negativos, aunque la tasa de falsos positivos sea chica, son muchos falsos positivos en números absolutos, y la precisión cae.
- La referencia del azar en PR es la prevalencia (líneas punteadas), no 0,5. Un AP de 0,11 con 1 % de urgentes es diez veces mejor que el azar.
- ¿Cuál informarían si Conecta tiene 2 % de urgentes? (Es la pregunta 1 de hoy.)
"""),
    ("md", """
## 2. Validar al azar con datos que cambian en el tiempo

Simulamos 24 meses de reclamos, 1.000 por mes. La relación entre las variables y la urgencia cambia de a poco (como en la demo de la semana 1). Tenemos 18 meses de historia y queremos saber cómo le va a ir al modelo en los próximos 6.

Comparamos dos formas de estimarlo con la historia: validación cruzada **mezclando al azar** y validación **temporal** con `TimeSeriesSplit`. Después medimos lo que de verdad pasó en los 6 meses siguientes.
"""),
    ("code", """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import KFold, TimeSeriesSplit, cross_val_score

rng = np.random.default_rng(0)
bloques_X, bloques_y = [], []
for mes in range(24):
    X_mes = rng.normal(size=(1000, 3))                # horas de corte, reclamos previos, uso de fibra
    z = 1.5 * X_mes[:, 0] + 1.0 * X_mes[:, 1] + (-1.5 + 0.15 * mes) * X_mes[:, 2] - 2
    bloques_X.append(X_mes)
    bloques_y.append((rng.random(1000) < 1 / (1 + np.exp(-z))).astype(int))
X = np.vstack(bloques_X); y = np.concatenate(bloques_y)  # ordenados por fecha
X_hist, y_hist, X_fut, y_fut = X[:18_000], y[:18_000], X[18_000:], y[18_000:]

modelo = LogisticRegression()
al_azar = cross_val_score(modelo, X_hist, y_hist, cv=KFold(5, shuffle=True, random_state=0), scoring="roc_auc")
temporal = cross_val_score(modelo, X_hist, y_hist, cv=TimeSeriesSplit(5), scoring="roc_auc")
p_fut = modelo.fit(X_hist, y_hist).predict_proba(X_fut)[:, 1]
real = roc_auc_score(y_fut, p_fut)

print("Al azar   ", np.round(al_azar, 3), f"media {al_azar.mean():.3f}")
print("Temporal  ", np.round(temporal, 3), f"media {temporal.mean():.3f}")
print(f"Lo que pasó en los 6 meses siguientes: {real:.3f}")

plt.figure(figsize=(7, 3.2))
plt.plot(range(1, 6), al_azar, marker="o", color="#9bb", label="Pliegues al azar")
plt.plot(range(1, 6), temporal, marker="o", color="#0f6fc6", label="Pliegues temporales")
plt.axhline(real, color="#c60", linestyle="--", label="Desempeño real en el futuro")
plt.xticks(range(1, 6)); plt.xlabel("Pliegue"); plt.ylabel("ROC-AUC")
plt.legend(fontsize=8); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- Mezclando al azar, el modelo entrena con reclamos de todos los meses, también posteriores a los que valida: los pliegues dan todos parecido y la estimación es optimista.
- Con pliegues temporales, el desempeño **baja de un pliegue al siguiente**: esa caída es la señal de deriva, y anticipa lo que pasa en el futuro.
- Ninguna de las dos acierta exacto, pero la temporal es la única honesta. En el trabajo práctico, ordenen por fecha antes de partir.
"""),
    ("md", """
## 3. ¿Cuánto vale una diferencia de 0,01?

Una métrica sobre el conjunto de prueba es una estimación: con otra muestra de prueba daría otro número. Entrenamos un modelo una vez y lo evaluamos en 300 conjuntos de prueba **nuevos** de cada tamaño, todos de la misma población.
"""),
    ("code", """
def reclamos(n, rng):
    X = rng.normal(size=(n, 4))
    z = 1.2 * X[:, 0] + 0.8 * X[:, 1] - 0.5 * X[:, 2] - 3
    return X, (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)

rng = np.random.default_rng(1)
modelo = LogisticRegression().fit(*reclamos(10_000, rng))

plt.figure(figsize=(7, 3.2))
for n, color in [(300, "#c60"), (1_000, "#48a"), (5_000, "#0f6fc6")]:
    aps = []
    for _ in range(300):
        X_p, y_p = reclamos(n, rng)
        aps.append(average_precision_score(y_p, modelo.predict_proba(X_p)[:, 1]))
    bajo, alto = np.percentile(aps, [2.5, 97.5])
    plt.hist(aps, bins=30, alpha=0.6, color=color, label=f"n = {n}: de {bajo:.2f} a {alto:.2f}")
    print(f"prueba de {n:5d} reclamos: el 95 % de las veces el AP cae entre {bajo:.3f} y {alto:.3f}")
plt.xlabel("PR-AUC (AP) medida en la prueba"); plt.ylabel("Conjuntos de prueba")
plt.title("El mismo modelo, medido en distintas pruebas"); plt.legend(fontsize=8)
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- El modelo es siempre el mismo. Lo único que cambia es la muestra con la que lo medimos.
- Con 300 reclamos de prueba, un grupo puede decir que su modelo «mejoró 0,05» solo por suerte.
- En la práctica no podemos sacar 300 pruebas nuevas: tenemos una sola. El **bootstrap** imita este experimento remuestreando esa única prueba; lo hacemos en el laboratorio.
- Para comparar dos modelos, se usa el bootstrap **pareado** (los mismos índices para los dos) o McNemar, y se mira si el intervalo de la diferencia incluye el cero.
"""),
]

GUIA = [
    ("md", """
En este laboratorio evaluamos un clasificador desbalanceado de punta a punta: métricas de la matriz de confusión, curvas ROC y PR, calibración, costo-beneficio, validación cruzada estratificada y temporal, e intervalos por bootstrap.

Las celdas comparten variables: corré todo en orden.
"""),
    ("ejercicio", {
        "consigna": """
Escribí `metricas`, que recibe los cuatro valores de la matriz de confusión y devuelve un diccionario con `exactitud`, `precision`, `exhaustividad` y `f1`. Probala con el modelo de prioridad de la diapositiva (10.000 reclamos, 8 % urgentes, umbral 0,5) y con el modelo **trivial** que nunca marca urgente.

Para el trivial, la precisión no está definida (0 / 0): devolvé 0 en ese caso.
""",
        "inicio": """
def metricas(vp, fp, fn, vn):
    exactitud = ...
    precision = ...
    exhaustividad = ...
    f1 = ...
    return {"exactitud": exactitud, "precision": precision, "exhaustividad": exhaustividad, "f1": f1}

modelo = metricas(vp=600, fp=400, fn=200, vn=8_800)
trivial = metricas(vp=0, fp=0, fn=800, vn=9_200)
print("modelo ", {k: round(v, 2) for k, v in modelo.items()})
print("trivial", {k: round(v, 2) for k, v in trivial.items()})
""",
        "solucion": """
def metricas(vp, fp, fn, vn):
    exactitud = (vp + vn) / (vp + fp + fn + vn)
    precision = vp / (vp + fp) if vp + fp else 0.0
    exhaustividad = vp / (vp + fn)
    f1 = 2 * precision * exhaustividad / (precision + exhaustividad) if precision + exhaustividad else 0.0
    return {"exactitud": exactitud, "precision": precision, "exhaustividad": exhaustividad, "f1": f1}

modelo = metricas(vp=600, fp=400, fn=200, vn=8_800)
trivial = metricas(vp=0, fp=0, fn=800, vn=9_200)
print("modelo ", {k: round(v, 2) for k, v in modelo.items()})
print("trivial", {k: round(v, 2) for k, v in trivial.items()})
""",
        "comprobacion": """
esperado = {"exactitud": 0.94, "precision": 0.60, "exhaustividad": 0.75, "f1": 0.67}
assert all(abs(modelo[k] - v) < 0.005 for k, v in esperado.items()), modelo
assert abs(trivial["exactitud"] - 0.92) < 1e-9 and trivial["exhaustividad"] == 0 and trivial["f1"] == 0
""",
    }),
    ("md", """
**Para pensar:** el modelo trivial tiene 0,92 de exactitud y no encuentra ni un urgente. Con clases desbalanceadas, la exactitud casi no informa.

## El modelo del laboratorio

Generamos 20.000 reclamos sintéticos con 8 % de urgentes, como Conecta, y entrenamos un bosque aleatorio. Tarda unos segundos.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.92], class_sep=0.8, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=5, random_state=0, n_jobs=-1)
p = rf.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]     # p(urgente) del bosque en la prueba
print(f"{len(y_te)} reclamos de prueba, {y_te.mean():.1%} urgentes")
"""),
    ("ejercicio", {
        "consigna": "Calculá la ROC-AUC, la PR-AUC (precisión promedio, `average_precision_score`) y la prevalencia de la prueba, que es la PR-AUC del azar. Graficá las dos curvas con `RocCurveDisplay.from_predictions` y `PrecisionRecallDisplay.from_predictions`, con `plot_chance_level=True`.",
        "inicio": """
from sklearn.metrics import (PrecisionRecallDisplay, RocCurveDisplay,
                             average_precision_score, roc_auc_score)

...                                         # curva ROC
...                                         # curva PR
roc_auc = ...
pr_auc = ...
prevalencia = ...
print(f"ROC-AUC {roc_auc:.3f} | PR-AUC (AP) {pr_auc:.3f} | prevalencia {prevalencia:.3f}")
""",
        "solucion": """
from sklearn.metrics import (PrecisionRecallDisplay, RocCurveDisplay,
                             average_precision_score, roc_auc_score)

RocCurveDisplay.from_predictions(y_te, p, plot_chance_level=True)
PrecisionRecallDisplay.from_predictions(y_te, p, plot_chance_level=True)
roc_auc = roc_auc_score(y_te, p)
pr_auc = average_precision_score(y_te, p)
prevalencia = y_te.mean()
print(f"ROC-AUC {roc_auc:.3f} | PR-AUC (AP) {pr_auc:.3f} | prevalencia {prevalencia:.3f}")
""",
        "comprobacion": """
assert abs(roc_auc - roc_auc_score(y_te, p)) < 1e-12 and abs(pr_auc - average_precision_score(y_te, p)) < 1e-12
assert abs(prevalencia - 0.084) < 0.002
assert pr_auc < roc_auc, "con desbalance, la PR-AUC suele quedar por debajo de la ROC-AUC"
assert pr_auc > 5 * prevalencia, "el bosque tiene que ser mucho mejor que el azar"
""",
    }),
    ("ejercicio", {
        "consigna": """
Calibrá un naive Bayes. Entrená un `GaussianNB` sin calibrar (`p_nb`) y otro envuelto en `CalibratedClassifierCV` con `method="isotonic"` y `cv=5` (`p_cal`). Para cada uno calculá el puntaje de Brier y la curva de calibración con 10 tramos uniformes.

Ojo: `calibration_curve` devuelve **primero la proporción real** y después la probabilidad predicha. Es un error frecuente invertirlas.
""",
        "inicio": """
from sklearn.calibration import CalibratedClassifierCV, CalibrationDisplay, calibration_curve
from sklearn.metrics import brier_score_loss
from sklearn.naive_bayes import GaussianNB

p_nb = ...
cal = ...
p_cal = ...

brier = {}
for nombre, q in [("naive Bayes", p_nb), ("isotónica", p_cal)]:
    real, pred = ...
    brier[nombre] = ...
    print(nombre, f"Brier {brier[nombre]:.4f}")
    print("  predicho", np.round(pred, 2))
    print("  real    ", np.round(real, 2))

CalibrationDisplay.from_predictions(y_te, p_nb, n_bins=10, strategy="uniform")
plt.show()
""",
        "solucion": """
from sklearn.calibration import CalibratedClassifierCV, CalibrationDisplay, calibration_curve
from sklearn.metrics import brier_score_loss
from sklearn.naive_bayes import GaussianNB

p_nb = GaussianNB().fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
cal = CalibratedClassifierCV(GaussianNB(), method="isotonic", cv=5)
p_cal = cal.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]

brier = {}
for nombre, q in [("naive Bayes", p_nb), ("isotónica", p_cal)]:
    real, pred = calibration_curve(y_te, q, n_bins=10, strategy="uniform")
    brier[nombre] = brier_score_loss(y_te, q)
    print(nombre, f"Brier {brier[nombre]:.4f}")
    print("  predicho", np.round(pred, 2))
    print("  real    ", np.round(real, 2))

CalibrationDisplay.from_predictions(y_te, p_nb, n_bins=10, strategy="uniform")
plt.show()
""",
        "comprobacion": """
assert brier["isotónica"] < brier["naive Bayes"], "calibrar tiene que bajar el Brier"
real_nb, pred_nb = calibration_curve(y_te, p_nb, n_bins=10, strategy="uniform")
assert (pred_nb - real_nb).mean() > 0.1, "el naive Bayes es sobreconfiado: predice más de lo que acierta"
assert abs(brier["naive Bayes"] - np.mean((p_nb - y_te) ** 2)) < 1e-12
""",
    }),
    ("ejercicio", {
        "consigna": """
Pasá la evaluación a pesos, con la matriz de costos de la semana 8: C_FP = $3.000 y C_FN = $12.000. Completá `costo(q, umbral)` y armá `escenarios` con el costo del bosque en cuatro casos: priorizar todo, no priorizar nada, umbral 0,5 y umbral 0,20. Mostralo cada 10.000 reclamos para comparar con la diapositiva.
""",
        "inicio": """
C_FP, C_FN = 3_000, 12_000

def costo(q, umbral):
    pred = q >= umbral
    ...

escala = 10_000 / len(y_te)
escenarios = {
    "priorizar todo": ...,
    "no priorizar nada": ...,
    "umbral 0,5": ...,
    "umbral 0,20": ...,
}
for nombre, c in escenarios.items():
    print(f"{nombre:18s} {c / 1e6:6.2f} M de pesos cada 10.000 reclamos")
""",
        "solucion": """
C_FP, C_FN = 3_000, 12_000

def costo(q, umbral):
    pred = q >= umbral
    fp = np.sum(pred & (y_te == 0))
    fn = np.sum(~pred & (y_te == 1))
    return fp * C_FP + fn * C_FN

escala = 10_000 / len(y_te)
escenarios = {
    "priorizar todo": costo(p, 0.0) * escala,
    "no priorizar nada": costo(p, 1.01) * escala,
    "umbral 0,5": costo(p, 0.5) * escala,
    "umbral 0,20": costo(p, 0.20) * escala,
}
for nombre, c in escenarios.items():
    print(f"{nombre:18s} {c / 1e6:6.2f} M de pesos cada 10.000 reclamos")
""",
        "comprobacion": """
assert abs(escenarios["priorizar todo"] - (y_te == 0).sum() * C_FP * escala) < 1
assert abs(escenarios["no priorizar nada"] - y_te.sum() * C_FN * escala) < 1
assert escenarios["umbral 0,20"] < escenarios["umbral 0,5"] < escenarios["no priorizar nada"]
""",
    }),
    ("md", """
## Validación cruzada e intervalos

Hasta acá usamos una sola partición. Ahora estimamos cuánto varía la métrica: con pliegues estratificados, con pliegues temporales y con bootstrap.
"""),
    ("ejercicio", {
        "consigna": "Hacé validación cruzada estratificada de una `LogisticRegression(max_iter=1000)` sobre todo `X, y`, con 5 pliegues mezclados (`shuffle=True, random_state=0`) y `scoring=\"average_precision\"`. Informá la AP de cada pliegue, la media y el desvío.",
        "inicio": """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score

skf = ...
ap = ...
print(f"AP por pliegue {np.round(ap, 3)}, media {ap.mean():.3f} ± {ap.std():.3f}")
""",
        "solucion": """
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
ap = cross_val_score(LogisticRegression(max_iter=1000), X, y, cv=skf, scoring="average_precision")
print(f"AP por pliegue {np.round(ap, 3)}, media {ap.mean():.3f} ± {ap.std():.3f}")
""",
        "comprobacion": """
assert len(ap) == 5
for _, te in skf.split(X, y):
    assert abs(y[te].mean() - y.mean()) < 0.005, "estratificada: cada pliegue con la misma proporción de urgentes"
assert ap.mean() < pr_auc, "la logística ordena peor que el bosque en estos datos"
""",
    }),
    ("ejercicio", {
        "consigna": """
Armá los pliegues de `TimeSeriesSplit(n_splits=4)` sobre `X` y guardá en `pliegues` la lista de pares `(entrenamiento, prueba)`. Imprimí qué índices usa cada uno. Después calculá la AP de la logística en cada pliegue temporal (`ap_temporal`).

Estos datos sintéticos no tienen fecha y suponemos que ya están ordenados. En tu trabajo práctico, **ordená por fecha antes de partir**.
""",
        "inicio": """
from sklearn.model_selection import TimeSeriesSplit

tss = TimeSeriesSplit(n_splits=4)
pliegues = ...
for tr, te in pliegues:
    print("entrena 0 a", tr.max(), "| prueba", te.min(), "a", te.max())
ap_temporal = ...
print("AP temporal", np.round(ap_temporal, 3))
""",
        "solucion": """
from sklearn.model_selection import TimeSeriesSplit

tss = TimeSeriesSplit(n_splits=4)
pliegues = list(tss.split(X))
for tr, te in pliegues:
    print("entrena 0 a", tr.max(), "| prueba", te.min(), "a", te.max())
ap_temporal = cross_val_score(LogisticRegression(max_iter=1000), X, y, cv=tss, scoring="average_precision")
print("AP temporal", np.round(ap_temporal, 3))
""",
        "comprobacion": """
assert len(pliegues) == 4 and len(ap_temporal) == 4
for tr, te in pliegues:
    assert tr.max() < te.min(), "siempre se prueba con datos posteriores a los de entrenamiento"
    assert tr.min() == 0, "la ventana de entrenamiento crece desde el principio"
assert [len(tr) for tr, _ in pliegues] == sorted(len(tr) for tr, _ in pliegues)
""",
    }),
    ("ejercicio", {
        "consigna": "Estimá un intervalo de confianza del 95 % para la PR-AUC del bosque con **bootstrap**: 1.000 veces, remuestreá con reposición los índices de la prueba (`rng.integers`), calculá la AP en esa muestra y, al final, tomá los percentiles 2,5 y 97,5.",
        "inicio": """
rng = np.random.default_rng(0)
aps = []
for _ in range(1000):
    i = ...
    aps.append(...)
ic = ...
print(f"PR-AUC {pr_auc:.3f}, IC 95 %: {np.round(ic, 3)}")
""",
        "solucion": """
rng = np.random.default_rng(0)
aps = []
for _ in range(1000):
    i = rng.integers(0, len(y_te), len(y_te))
    aps.append(average_precision_score(y_te[i], p[i]))
ic = np.percentile(aps, [2.5, 97.5])
print(f"PR-AUC {pr_auc:.3f}, IC 95 %: {np.round(ic, 3)}")
""",
        "comprobacion": """
assert len(aps) == 1000 and len(set(np.round(aps, 6))) > 900, "cada remuestreo tiene que dar un valor distinto"
assert ic[0] < pr_auc < ic[1]
assert 0.04 < ic[1] - ic[0] < 0.12, "con 6.000 casos de prueba, el intervalo mide unos 0,07"
""",
    }),
    ("md", """
## Antes de irte

- Si dos modelos de tu trabajo práctico difieren en menos que el ancho de este intervalo, no podés afirmar que uno sea mejor. Para compararlos, usá bootstrap **pareado**: los mismos índices `i` para los dos modelos, y mirá si el intervalo de la diferencia incluye el cero.
- Repetí este laboratorio con el modelo de tu trabajo práctico: la Entrega 4 pide validación, calibración y la métrica con su intervalo.
- La próxima clase seguimos con pruebas A/B, robustez, equidad y evaluación de LLMs.
"""),
]
