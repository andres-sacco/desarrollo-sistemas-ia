TITULO = "Pruebas A/B, robustez, equidad, interpretabilidad y evaluación de LLMs"

DEMO = [
    ("md", """
## 1. No mires antes de tiempo

Conecta quiere probar un modelo de prioridad nuevo. Antes de la prueba A/B corremos una **prueba A/A**: los dos grupos usan el mismo modelo, así que cualquier diferencia es puro azar. Con α = 0,05 esperamos un 5 % de falsos positivos.

Simulamos 5.000 pruebas A/A de 20 días, con 300 clientes por grupo y por día y una tasa de reclamos repetidos del 20 %. El analista impaciente mira el resultado varias veces y frena la prueba la primera vez que ve p < 0,05.

Preguntá antes de correr: **si miramos todos los días, ¿qué porcentaje de pruebas va a "encontrar" una diferencia que no existe?**
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
PRUEBAS, DIAS, POR_DIA, TASA = 5000, 20, 300, 0.20

# Reclamos repetidos acumulados en cada grupo, día por día
a = rng.binomial(POR_DIA, TASA, size=(PRUEBAS, DIAS)).cumsum(axis=1)
b = rng.binomial(POR_DIA, TASA, size=(PRUEBAS, DIAS)).cumsum(axis=1)
n = POR_DIA * np.arange(1, DIAS + 1)
p_comun = (a + b) / (2 * n)
z = (a / n - b / n) / np.sqrt(p_comun * (1 - p_comun) * 2 / n)
significativo = np.abs(z) > 1.96                 # p < 0,05 ese día

veces = [1, 2, 5, 10, 20]
falsos = []
for k in veces:
    dias_que_miro = np.linspace(DIAS / k, DIAS, k).round().astype(int) - 1
    falsos.append(100 * significativo[:, dias_que_miro].any(axis=1).mean())
    print(f"Mirando {k:2d} veces: {falsos[-1]:4.1f} % de falsos positivos")

plt.figure(figsize=(7, 3))
plt.bar([f"{k} vez" if k == 1 else f"{k} veces" for k in veces], falsos, color="#0f6fc6")
plt.axhline(5, color="gray", linestyle="--", label="5 % esperado")
plt.ylabel("% de pruebas A/A con falso positivo"); plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:** cada vez que miramos es otra oportunidad de que el azar cruce el umbral. Mirando todos los días, una de cada cuatro pruebas "encuentra" un efecto que no existe. Por eso la duración se fija antes de empezar (en Conecta, unos 6.000 clientes por grupo y dos semanas completas), o se usa un método secuencial pensado para mirar varias veces.
"""),
    ("md", """
## 2. SHAP: por qué este reclamo es urgente

Entrenamos un modelo de prioridad sobre reclamos sintéticos de Conecta y lo explicamos con SHAP. Para cada reclamo, SHAP reparte la diferencia entre la salida del modelo y la salida media (la **base**) entre las variables: **base + aportes = salida**. Acá la salida está en log-odds, la escala interna del modelo.
"""),
    ("code", """
import warnings
import pandas as pd
warnings.filterwarnings("ignore", message="IProgress not found")   # aviso de tqdm, no afecta
import shap
from sklearn.ensemble import HistGradientBoostingClassifier as HGB

def reclamos_conecta(n=4000, semilla=1):
    rng = np.random.default_rng(semilla)
    df = pd.DataFrame({
        "previos": rng.poisson(1.5, n),                  # reclamos en los últimos 90 días
        "horas_corte": rng.exponential(5, n).round(1),   # horas sin servicio
        "rural": (rng.random(n) < 0.3).astype(int),
        "fibra": (rng.random(n) < 0.4).astype(int),
        "antiguedad": rng.integers(1, 120, n),           # meses como cliente
    })
    z = (-2.5 + 0.6 * df.previos + 0.15 * df.horas_corte + 0.8 * df.rural
         - 0.5 * df.fibra - 0.005 * df.antiguedad)
    df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return df

df = reclamos_conecta()
X, y = df.drop(columns="urgente"), df["urgente"]
modelo = HGB(max_depth=3, random_state=0).fit(X, y)

explicador = shap.TreeExplainer(modelo)
valores = explicador(X.iloc[:300])               # una muestra chica alcanza
shap.plots.beeswarm(valores, show=False)
plt.title("Global: qué pesa en el modelo"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Qué mirar:** cada punto es un reclamo; el color es el valor de la variable y la posición, cuánto empuja hacia urgente. Muchos reclamos previos y muchas horas de corte empujan a la derecha; la fibra empuja a la izquierda. Ahora miramos **un** reclamo.
"""),
    ("code", """
prob = modelo.predict_proba(X.iloc[:300])[:, 1]
caso = int(np.argmin(np.abs(prob - 0.5)))      # un caso dudoso: probabilidad cerca de 0,5
print(f"Probabilidad de urgente: {prob[caso]:.2f}")
print(X.iloc[caso].to_dict())
shap.plots.waterfall(valores[caso], show=False)
plt.title("Local: por qué este reclamo"); plt.tight_layout(); plt.show()

salida = modelo.decision_function(X.iloc[[caso]])[0]
print(f"base {valores.base_values[caso]:.3f} + aportes {valores.values[caso].sum():.3f} = {salida:.3f} (salida del modelo)")
"""),
    ("md", """
## 3. LIME puede variar entre corridas

LIME explica un caso de otra forma: genera vecinos perturbados al azar, le pregunta al modelo y ajusta un modelo lineal local. Lo armamos en pocas líneas y lo corremos con cinco semillas distintas sobre el mismo reclamo.
"""),
    ("code", """
from sklearn.linear_model import Ridge

def mini_lime(x, semilla, n=300):
    rng = np.random.default_rng(semilla)
    escala = X.std().to_numpy()
    vecinos = x + rng.normal(size=(n, len(x))) * escala * 0.5
    pred = modelo.predict_proba(pd.DataFrame(vecinos, columns=X.columns))[:, 1]
    peso = np.exp(-((vecinos - x) / escala) ** 2).sum(axis=1)   # más peso a los más cercanos
    lineal = Ridge(alpha=1.0).fit((vecinos - x) / escala, pred, sample_weight=peso)
    return lineal.coef_

x = X.iloc[caso].to_numpy(dtype=float)
lime = pd.DataFrame([mini_lime(x, s) for s in range(5)], columns=X.columns)
print(lime.round(3))
print("\\nRanking de variables en cada corrida:")
print(lime.abs().apply(lambda fila: list(fila.sort_values(ascending=False).index[:3]), axis=1).to_string())
"""),
    ("md", """
**Para comentar en clase:**

- Los coeficientes cambian de una corrida a otra porque los vecinos son aleatorios. Si el ranking cambia, ¿cuál le mostramos al operador?
- Compará con el gráfico de cascada: SHAP le da a `rural` un aporte de −0,23 y LIME casi cero. Miden cosas distintas (SHAP compara contra la media de los datos; LIME, contra vecinos cercanos), así que no tienen por qué coincidir.
- SHAP con `TreeExplainer` es exacto para árboles: la misma entrada da siempre la misma explicación, y la suma cierra con la salida del modelo.
- En Conecta, cada decisión guarda los tres aportes SHAP más grandes junto con la probabilidad. Lo hacemos en el laboratorio.
"""),
]

GUIA = [
    ("md", """
En este laboratorio evaluamos el sistema de Conecta más allá de la exactitud: dimensionamos una prueba A/B, auditamos la equidad del motor de decisión entre zonas, guardamos la explicación SHAP de cada decisión y evaluamos el recuperador y la fidelidad del asistente RAG.

Corré primero esta celda con las importaciones.
"""),
    ("code", """
import math
import numpy as np
import pandas as pd
from scipy.stats import norm
from fairlearn.metrics import MetricFrame, selection_rate, true_positive_rate, false_positive_rate
"""),
    ("ejercicio", {
        "consigna": """
Antes de una prueba A/B se calcula cuántos clientes hacen falta por grupo:

$$n = \\frac{(z_{1-\\alpha/2} + z_{1-\\beta})^2 \\, (p_1(1-p_1) + p_2(1-p_2))}{(p_1 - p_2)^2}$$

Escribí `tamano_por_grupo(p1, p2, alfa=0.05, potencia=0.8)` con `norm.ppf` y redondeá hacia arriba. Calculá el tamaño para bajar los reclamos repetidos de 20 % a 18 %. Si cada día entran 900 clientes nuevos por grupo, ¿cuántos días dura la prueba?
""",
        "inicio": """
def tamano_por_grupo(p1, p2, alfa=0.05, potencia=0.8):
    z_alfa = ...
    z_beta = ...
    ...

n = tamano_por_grupo(0.20, 0.18)
dias = ...
print(n, "clientes por grupo,", dias, "días")
""",
        "solucion": """
def tamano_por_grupo(p1, p2, alfa=0.05, potencia=0.8):
    z_alfa = norm.ppf(1 - alfa / 2)
    z_beta = norm.ppf(potencia)
    return math.ceil((z_alfa + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2)

n = tamano_por_grupo(0.20, 0.18)
dias = math.ceil(n / 900)
print(n, "clientes por grupo,", dias, "días")
# Conviene redondear a semanas completas: 14 días, más 7 para medir los reclamos repetidos.
""",
        "comprobacion": """
assert 6000 <= n <= 6100, "la diapositiva da unos 6.036 por grupo"
assert dias == 7
assert tamano_por_grupo(0.20, 0.19) > 3 * n, "un efecto más chico necesita mucha más muestra"
""",
    }),
    ("md", """
## Auditoría de equidad

Empezamos con el ejemplo de la diapositiva: 1.000 reclamos urbanos y 400 rurales, con el valor real (`y`, urgente o no) y la decisión del modelo (`p`).
"""),
    ("code", """
def bloque(zona, y, p, n):
    return pd.DataFrame({"zona": [zona] * n, "y": y, "p": p})

df = pd.concat([
    bloque("urbana", 1, 1, 240), bloque("urbana", 1, 0, 60),
    bloque("urbana", 0, 1, 60), bloque("urbana", 0, 0, 640),
    bloque("rural", 1, 1, 96), bloque("rural", 1, 0, 64),
    bloque("rural", 0, 1, 24), bloque("rural", 0, 0, 216)], ignore_index=True)
df.groupby("zona")[["y", "p"]].mean()
"""),
    ("ejercicio", {
        "consigna": "Calculá a mano, con `groupby` de pandas, la **tasa de selección** por zona (proporción marcada urgente) y la **tasa de verdaderos positivos** por zona (proporción marcada urgente entre los urgentes reales). Guardalas en las series `seleccion` y `tpr`. ¿Se cumple la paridad demográfica? ¿Y la igualdad de oportunidades?",
        "inicio": """
seleccion = ...
tpr = ...
print(seleccion, tpr, sep="\\n\\n")
""",
        "solucion": """
seleccion = df.groupby("zona")["p"].mean()                 # paridad demográfica
tpr = df[df["y"] == 1].groupby("zona")["p"].mean()         # igualdad de oportunidades
print(seleccion, tpr, sep="\\n\\n")
# Selección igual (0,30 y 0,30): hay paridad demográfica.
# TPR distinta (0,80 y 0,60): no hay igualdad de oportunidades.
""",
        "comprobacion": """
assert round(seleccion["urbana"], 2) == round(seleccion["rural"], 2) == 0.30
assert round(tpr["urbana"], 2) == 0.80 and round(tpr["rural"], 2) == 0.60
""",
    }),
    ("ejercicio", {
        "consigna": "Hacé lo mismo con `MetricFrame` de fairlearn, agregando la **tasa de falsos positivos** (`false_positive_rate`) para revisar las probabilidades igualadas. Guardá el `MetricFrame` en `mf` y las brechas (`mf.difference()`) en `brechas`.",
        "inicio": """
mf = MetricFrame(
    metrics=...,
    y_true=..., y_pred=..., sensitive_features=...)
brechas = ...
print(mf.by_group, brechas, sep="\\n\\n")
""",
        "solucion": """
mf = MetricFrame(
    metrics={"sel": selection_rate, "tpr": true_positive_rate, "fpr": false_positive_rate},
    y_true=df["y"], y_pred=df["p"], sensitive_features=df["zona"])
brechas = mf.difference()
print(mf.by_group, brechas, sep="\\n\\n")
""",
        "comprobacion": """
assert set(mf.by_group.columns) == {"sel", "tpr", "fpr"}
assert abs(brechas["sel"]) < 1e-9 and abs(brechas["tpr"] - 0.20) < 1e-9
assert abs(mf.by_group.loc["rural", "fpr"] - 0.10) < 1e-9, "24 falsos positivos sobre 240 no urgentes"
""",
    }),
    ("md", """
## El registro de decisiones del motor

En el trabajo práctico la auditoría se hace sobre el registro de decisiones (`decisiones.csv`). Acá lo simulamos: para cada reclamo, la zona, si era urgente de verdad y la probabilidad que dio el modelo. En la zona rural el modelo tiene menos información, y la tasa de urgentes reales es más alta.
"""),
    ("code", """
def registro_decisiones(n=3000, semilla=0):
    rng = np.random.default_rng(semilla)
    zona = np.where(rng.random(n) < 0.3, "rural", "urbana")
    y = (rng.random(n) < np.where(zona == "rural", 0.4, 0.3)).astype(int)
    senal = np.where(zona == "rural", 1.0, 1.6)          # el modelo distingue peor en la zona rural
    prob = 1 / (1 + np.exp(-(senal * (2 * y - 1) + rng.normal(size=n) - 0.8)))
    return pd.DataFrame({"zona": zona, "y": y, "prob": prob.round(3)})

decisiones = registro_decisiones()
decisiones.head()
"""),
    ("ejercicio", {
        "consigna": """
1. Marcá urgente todo reclamo con `prob >= 0.5` (columna `p`) y auditá con `MetricFrame` la selección y la TPR por zona. Guardalo en `mf_motor`.
2. Para cerrar la brecha de oportunidades, buscá el **umbral rural más alto** (entre 0,05 y 0,50, de a 0,01) con el que la TPR rural llegue al menos a la TPR urbana. Guardalo en `umbral_rural`.
3. Calculá la tasa de selección rural con ese umbral. ¿Qué pasó con la paridad demográfica?
""",
        "inicio": """
decisiones["p"] = ...
mf_motor = ...
print(mf_motor.by_group)

rural = decisiones[decisiones["zona"] == "rural"]
tpr_urbana = mf_motor.by_group.loc["urbana", "tpr"]

def tpr_rural(umbral):
    ...

umbral_rural = ...
seleccion_rural = ...
print(f"Umbral rural {umbral_rural:.2f}: TPR {tpr_rural(umbral_rural):.2f}, selección {seleccion_rural:.2f}")
""",
        "solucion": """
decisiones["p"] = (decisiones["prob"] >= 0.5).astype(int)
mf_motor = MetricFrame(metrics={"sel": selection_rate, "tpr": true_positive_rate},
                       y_true=decisiones["y"], y_pred=decisiones["p"],
                       sensitive_features=decisiones["zona"])
print(mf_motor.by_group)

rural = decisiones[decisiones["zona"] == "rural"]
tpr_urbana = mf_motor.by_group.loc["urbana", "tpr"]

def tpr_rural(umbral):
    urgentes = rural[rural["y"] == 1]
    return (urgentes["prob"] >= umbral).mean()

candidatos = [u for u in np.arange(0.05, 0.51, 0.01).round(2) if tpr_rural(u) >= tpr_urbana]
umbral_rural = max(candidatos)
seleccion_rural = (rural["prob"] >= umbral_rural).mean()
print(f"Umbral rural {umbral_rural:.2f}: TPR {tpr_rural(umbral_rural):.2f}, selección {seleccion_rural:.2f}")
# Igualamos la oportunidad, pero ahora la zona rural tiene mucha más selección:
# con tasas base distintas no se pueden cumplir los dos criterios a la vez.
""",
        "comprobacion": """
brecha = mf_motor.difference()["tpr"]
assert brecha > 0.15, "con un único umbral, la brecha de TPR es grande"
assert umbral_rural < 0.5 and tpr_rural(umbral_rural) >= tpr_urbana
assert tpr_rural(round(umbral_rural + 0.01, 2)) < tpr_urbana, "buscá el umbral más alto que cumple"
assert seleccion_rural > mf_motor.by_group.loc["urbana", "sel"] + 0.1, "se rompe la paridad demográfica"
""",
    }),
    ("md", """
## Cada decisión con su explicación

Para la Entrega 4, cada decisión del registro guarda los tres aportes SHAP más grandes junto con la probabilidad. Entrenamos un modelo de prioridad sobre reclamos sintéticos.
"""),
    ("code", """
import warnings
warnings.filterwarnings("ignore", message="IProgress not found")   # aviso de tqdm, no afecta
import shap
from sklearn.ensemble import HistGradientBoostingClassifier as HGB

rng = np.random.default_rng(1)
n = 4000
reclamos = pd.DataFrame({
    "previos": rng.poisson(1.5, n), "horas_corte": rng.exponential(5, n).round(1),
    "rural": (rng.random(n) < 0.3).astype(int), "fibra": (rng.random(n) < 0.4).astype(int),
    "antiguedad": rng.integers(1, 120, n)})
z = (-2.5 + 0.6 * reclamos.previos + 0.15 * reclamos.horas_corte + 0.8 * reclamos.rural
     - 0.5 * reclamos.fibra - 0.005 * reclamos.antiguedad)
urgente = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
modelo = HGB(max_depth=3, random_state=0).fit(reclamos, urgente)
explicador = shap.TreeExplainer(modelo)
"""),
    ("ejercicio", {
        "consigna": "Escribí `registrar(fila)`, que recibe un reclamo (un `DataFrame` de una fila) y devuelve un diccionario con `prob` (probabilidad de urgente), `decision` (`\"urgente\"` si `prob >= 0.5`, si no `\"normal\"`), `base` (valor base de SHAP) y `top3`: una lista de pares `(variable, aporte)` con los tres aportes SHAP de mayor valor **absoluto**, ordenados de mayor a menor. Usá `explicador(fila)`.",
        "inicio": """
def registrar(fila):
    explicacion = explicador(fila)
    aportes = ...
    ...
    return {"prob": ..., "decision": ..., "base": ..., "top3": ...}

for i in (0, 1, 2):
    print(registrar(reclamos.iloc[[i]]))
""",
        "solucion": """
def registrar(fila):
    explicacion = explicador(fila)
    aportes = dict(zip(fila.columns, explicacion.values[0]))
    top3 = sorted(aportes.items(), key=lambda par: abs(par[1]), reverse=True)[:3]
    prob = modelo.predict_proba(fila)[0, 1]
    return {"prob": round(float(prob), 3), "decision": "urgente" if prob >= 0.5 else "normal",
            "base": float(explicacion.base_values[0]),
            "top3": [(v, round(float(a), 3)) for v, a in top3]}

for i in (0, 1, 2):
    print(registrar(reclamos.iloc[[i]]))
""",
        "comprobacion": """
fila = reclamos.iloc[[5]]
r = registrar(fila)
assert len(r["top3"]) == 3 and r["decision"] in ("urgente", "normal")
assert [abs(a) for _, a in r["top3"]] == sorted([abs(a) for _, a in r["top3"]], reverse=True)
aportes = explicador(fila).values[0]
assert abs(r["base"] + aportes.sum() - modelo.decision_function(fila)[0]) < 1e-4, "base + aportes = salida (en log-odds)"
""",
    }),
    ("md", """
## Evaluación del asistente RAG

El asistente de Conecta busca procedimientos y responde al operador. Evaluamos por separado lo que **recupera** y lo que **genera**. El recuperador es el de `recall.py`: TF-IDF y similitud coseno sobre cinco procedimientos.
"""),
    ("code", """
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

procs = {"P1": "corte total del servicio: revisar el nodo de la zona",
         "P2": "internet lento: medir velocidad y reiniciar el módem",
         "P3": "factura con cargo duplicado: bonificar el importe",
         "P4": "fibra sin señal: revisar la potencia de la ONT",
         "P5": "tormenta: priorizar los cortes masivos por zona"}
ids, vec = list(procs), TfidfVectorizer().fit(procs.values())
M = vec.transform(procs.values())

def buscar(pregunta, k):
    sim = cosine_similarity(vec.transform([pregunta]), M)[0]
    return [ids[i] for i in sim.argsort()[::-1][:k]]

evalset = [  # pregunta, procedimientos relevantes
    ("Me cobraron dos veces la factura", {"P3"}),
    ("Desde la tormenta no tengo servicio", {"P5", "P1"}),
    ("La fibra nueva no tiene señal", {"P4"}),
    ("Internet anda muy lento a la noche", {"P2"}),
    ("Se cortó el servicio en todo el barrio", {"P1", "P5"}),
    ("La ONT tiene la luz roja", {"P4"}),
    ("Me llegó un cargo que no reconozco", {"P3"}),
    ("El módem se reinicia solo y anda lento", {"P2"}),
]
"""),
    ("ejercicio", {
        "consigna": "Escribí `recall_at_k(evalset, k)`: para cada pregunta, la proporción de sus procedimientos relevantes que aparecen entre los `k` primeros que devuelve `buscar`; devolvé el promedio. Calculalo para k = 1 y k = 3. Después, buscá qué preguntas fallan con k = 1 e imprimí lo que recuperó el buscador: ¿por qué falla?",
        "inicio": """
def recall_at_k(evalset, k):
    ...

for k in (1, 3):
    print(f"recall@{k} = {recall_at_k(evalset, k):.2f}")

for pregunta, relevantes in evalset:
    ...
""",
        "solucion": """
def recall_at_k(evalset, k):
    r = [len(set(buscar(q, k)) & relevantes) / len(relevantes) for q, relevantes in evalset]
    return sum(r) / len(r)

for k in (1, 3):
    print(f"recall@{k} = {recall_at_k(evalset, k):.2f}")

for pregunta, relevantes in evalset:
    if not set(buscar(pregunta, 1)) & relevantes:
        print(f"Falla: {pregunta!r} -> {buscar(pregunta, 3)}, relevantes {relevantes}")
# "Me cobraron dos veces la factura" trae primero P4: palabras vacías como "la" pesan en TF-IDF.
""",
        "comprobacion": """
assert abs(recall_at_k(evalset[:3], 1) - 0.50) < 1e-9 and recall_at_k(evalset[:3], 3) == 1.0, "con las 3 preguntas de la diapositiva: 0,50 y 1,00"
assert recall_at_k(evalset, 3) >= recall_at_k(evalset, 1), "con más documentos, el recall no puede bajar"
assert abs(recall_at_k(evalset, 1) - 0.75) < 1e-9
""",
    }),
    ("md", """
## Fidelidad de las respuestas

Aplicamos la rúbrica de fidelidad: **2** si todas las afirmaciones están en el contexto, **1** si alguna no está pero no lo contradice, **0** si lo contradice o inventa un procedimiento. El docente ya puntuó seis respuestas a mano. En clase usaríamos un LLM como juez con el prompt de la diapositiva; acá, sin conexión, programamos un **juez simple** y medimos cuánto coincide con la evaluación humana.
"""),
    ("code", """
respuestas = [  # contexto recuperado, respuesta del asistente, puntaje humano
    (procs["P2"], "Hay que medir la velocidad y reiniciar el módem.", 2),
    (procs["P3"], "Corresponde bonificar el importe del cargo duplicado.", 2),
    (procs["P4"], "Revisar la potencia de la ONT y cambiar el cable de red.", 1),
    (procs["P1"], "Revisar el nodo de la zona y ofrecer un mes gratis.", 1),
    (procs["P5"], "Mandar un técnico a cada domicilio por orden de llegada.", 0),
    (procs["P2"], "No medir la velocidad ni reiniciar el módem.", 0),
]
"""),
    ("ejercicio", {
        "consigna": """
Escribí `juez_simple(contexto, respuesta)`: toma las palabras de la respuesta de 4 letras o más (en minúscula y sin signos de puntuación) y calcula qué proporción aparece en el contexto. Devuelve 2 si la proporción es al menos 0,8; 1 si es al menos 0,4; si no, 0. Después calculá `acuerdo`: la proporción de respuestas en las que el juez coincide con el puntaje humano. ¿En cuál se equivoca y por qué? ¿Qué haría distinto un LLM como juez?
""",
        "inicio": """
import re

def juez_simple(contexto, respuesta):
    palabras = ...
    ...

puntajes = [juez_simple(c, r) for c, r, _ in respuestas]
acuerdo = ...
print(puntajes, f"acuerdo con la evaluación humana: {acuerdo:.2f}")
""",
        "solucion": """
import re

def juez_simple(contexto, respuesta):
    palabras = [p for p in re.findall(r"\\w+", respuesta.lower()) if len(p) >= 4]
    en_contexto = sum(p in contexto.lower() for p in palabras) / len(palabras)
    if en_contexto >= 0.8:
        return 2
    return 1 if en_contexto >= 0.4 else 0

puntajes = [juez_simple(c, r) for c, r, _ in respuestas]
acuerdo = np.mean([j == h for j, (_, _, h) in zip(puntajes, respuestas)])
print(puntajes, f"acuerdo con la evaluación humana: {acuerdo:.2f}")
# Falla en la última: usa las mismas palabras que el contexto pero lo contradice: le agrega un "no".
# Un LLM como juez entiende la negación, pero hay que calibrarlo igual contra la evaluación humana.
""",
        "comprobacion": """
assert juez_simple(procs["P2"], "Hay que medir la velocidad y reiniciar el módem.") == 2
assert juez_simple(procs["P5"], "Mandar un técnico a cada domicilio por orden de llegada.") == 0
assert puntajes[-1] == 2, "el juez simple no ve la contradicción"
assert abs(acuerdo - 5 / 6) < 1e-9
""",
    }),
    ("md", """
## Para pensar

- En la auditoría, igualar la TPR rompió la paridad demográfica. ¿Cuál de los dos criterios importa más en Conecta, donde marcar urgente significa una visita rápida?
- El recuperador falla por palabras como "la". ¿Cómo lo mejorarías? Probá `TfidfVectorizer(stop_words=[...])` con una lista de palabras vacías en español.

## Antes de irte

La Entrega 4 es la semana que viene: umbrales por matriz de costos, registro de cada decisión con su SHAP, validación y calibración, auditoría de equidad y el plan de la prueba A/B con hipótesis, métrica primaria, tamaño y duración.
"""),
]
