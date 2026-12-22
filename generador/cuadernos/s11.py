TITULO = "Soporte a la decisión, reglas y optimización"

DEMO = [
    ("md", """
## 1. El umbral lo ponen los costos, no el modelo

El modelo de prioridad de Conecta devuelve una probabilidad de urgencia p. Para cada reclamo hay dos decisiones posibles, y cada una tiene un costo esperado:

- **Priorizar**: cuesta C_FP solo si el reclamo no era urgente, o sea (1 − p) · C_FP.
- **No priorizar**: cuesta C_FN solo si era urgente, o sea p · C_FN.

Dejamos fijo C_FN = $12.000 y probamos tres precios para la visita de más (C_FP). Mirá dónde se cruzan las rectas.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

C_FN = 12_000
p = np.linspace(0, 1, 201)

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(p, p * C_FN, color="black", label="No priorizar: p · 12.000")
for C_FP, color in [(1_500, "#9bb"), (3_000, "#0f6fc6"), (6_000, "#48a")]:
    umbral = C_FP / (C_FP + C_FN)
    ax.plot(p, (1 - p) * C_FP, color=color, label=f"Priorizar con C_FP = {C_FP}")
    ax.axvline(umbral, color=color, linestyle=":")
    print(f"C_FP = {C_FP:>5}  ->  umbral óptimo {umbral:.2f}")
ax.set_xlim(0, 0.6); ax.set_ylim(0, 7000)
ax.set_xlabel("Probabilidad de urgencia (p)"); ax.set_ylabel("Costo esperado ($)")
ax.set_title("Cada precio de la visita mueve el cruce")
ax.legend(fontsize=8); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para preguntar al curso:**

- Con C_FP = 3.000, un reclamo con p = 0,30, ¿se prioriza? (Sí: 2.100 contra 3.600.) ¿Y con el umbral 0,5 por defecto?
- Si la visita técnica pasa a costar el doble, ¿hay que reentrenar el modelo? (No: cambia el umbral, el modelo sigue igual.)
- ¿Quién tiene que poner estos precios: el equipo de datos o el negocio?
"""),
    ("md", """
## 2. La fórmula supone probabilidades calibradas

p* = C_FP / (C_FP + C_FN) vale si, cuando el modelo dice 0,3, acierta cerca del 30 % de las veces. Comparamos dos modelos que **ordenan igual** los reclamos (misma ROC-AUC), pero uno subestima sistemáticamente la urgencia. Para cada umbral calculamos el costo total en validación.
"""),
    ("code", """
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.85], random_state=1)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.3, stratify=y, random_state=1)
p_bien = LogisticRegression().fit(X_tr, y_tr).predict_proba(X_va)[:, 1]
log_odds = np.log(p_bien / (1 - p_bien))
p_baja = 1 / (1 + np.exp(-(log_odds - 2)))     # mismo orden, probabilidades más bajas

C_FP = 3_000
def costo(q, umbral):
    pred = q >= umbral
    return np.sum(pred & (y_va == 0)) * C_FP + np.sum(~pred & (y_va == 1)) * C_FN

grilla = np.arange(0.01, 0.96, 0.01)
fig, ax = plt.subplots(figsize=(7, 3.5))
for nombre, q, color in [("Calibrado", p_bien, "#0f6fc6"), ("Subestima", p_baja, "#c60")]:
    costos = np.array([costo(q, u) for u in grilla]) / 1e6
    mejor = grilla[np.argmin(costos)]
    ax.plot(grilla, costos, color=color, label=f"{nombre}: mejor umbral {mejor:.2f}")
    print(f"{nombre:10s} ROC-AUC {roc_auc_score(y_va, q):.3f} | costo con 0,20: "
          f"{costo(q, 0.20) / 1e6:.2f} M | con {mejor:.2f}: {costos.min():.2f} M")
ax.axvline(0.20, color="gray", linestyle="--", label="Umbral teórico 0,20")
ax.set_xlabel("Umbral"); ax.set_ylabel("Costo total (millones de $)")
ax.set_ylim(1.5, 6); ax.legend(fontsize=8); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:** los dos modelos ordenan igual de bien, pero con el que subestima, el umbral 0,20 cuesta mucho más que su umbral de menor costo. Dos lecciones:

- Si no sabés si p está calibrada, elegí el umbral en **validación**, con la grilla, como vamos a hacer en el laboratorio.
- ROC-AUC no mide calibración. En la semana 10 vemos cómo medirla y corregirla.
"""),
    ("md", """
## 3. Voraz o óptimo: asignar técnicos

Seis técnicos, doce visitas, dos visitas por técnico. La heurística **voraz** toma las visitas en el orden en que llegan y le da cada una al técnico libre más cercano. El **óptimo** lo calcula un solver. Para no adelantar el laboratorio, acá usamos `linear_sum_assignment`: duplicamos cada técnico (uno por turno) y queda un problema de asignación uno a uno.

Repetimos con 300 días distintos de minutos de viaje al azar.
"""),
    ("code", """
from scipy.optimize import linear_sum_assignment

def voraz(minutos, capacidad=2):
    libres = np.full(minutos.shape[0], capacidad)
    total = 0
    for j in range(minutos.shape[1]):              # visitas en orden de llegada
        i = int(np.argmin(np.where(libres > 0, minutos[:, j], np.inf)))
        libres[i] -= 1
        total += minutos[i, j]
    return total

def optimo(minutos, capacidad=2):
    turnos = np.repeat(minutos, capacidad, axis=0)  # cada técnico, una fila por turno
    filas, columnas = linear_sum_assignment(turnos)
    return turnos[filas, columnas].sum()

rng = np.random.default_rng(0)
extra = []
for _ in range(300):
    minutos = rng.integers(5, 61, size=(6, 12))
    extra.append(100 * (voraz(minutos) / optimo(minutos) - 1))
extra = np.array(extra)
print(f"La voraz usa en promedio {extra.mean():.0f} % más minutos que el óptimo (peor día: {extra.max():.0f} %)")

plt.figure(figsize=(7, 3))
plt.hist(extra, bins=25, color="#48a")
plt.xlabel("Minutos de más de la voraz respecto del óptimo (%)"); plt.ylabel("Días")
plt.title("La primera idea no suele ser la mejor"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- ¿Por qué falla la voraz? Le da la visita al técnico más cercano *ahora*, sin pensar que ese técnico podía hacer falta para una visita que llega después.
- Con 6 técnicos y 12 visitas, el óptimo sale en milisegundos. Para ordenar las rutas de cada técnico (un problema tipo viajante) el exacto crece muy rápido, y ahí sí se usan heurísticas con búsqueda local como 2-opt.
- En el laboratorio planteamos la asignación como programación lineal con `linprog`, que admite agregar restricciones nuevas.
"""),
]

GUIA = [
    ("md", """
En este laboratorio armamos el **motor de decisión de Conecta**: un modelo estima p(urgente), un umbral elegido por costos convierte p en una acción, una tabla de reglas resuelve los casos de política y, al final, asignamos las visitas a los técnicos con programación lineal.

Trabajamos con datos sintéticos para que todos tengan los mismos números. Corré esta celda: genera 20.000 reclamos con un 15 % de urgentes y entrena una regresión logística.
"""),
    ("code", """
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.85], random_state=0)
X_tr, X_va, y_tr, y_va = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
p = LogisticRegression().fit(X_tr, y_tr).predict_proba(X_va)[:, 1]   # p(urgente) en validación
C_FP, C_FN = 3_000, 12_000           # pesos por falso positivo y por falso negativo

print(f"{len(y_va)} reclamos de validación, {y_va.mean():.1%} urgentes")
"""),
    ("ejercicio", {
        "consigna": "Completá `costo(umbral)`: priorizamos los reclamos con `p >= umbral`, contamos falsos positivos (priorizados que no eran urgentes) y falsos negativos (urgentes no priorizados), y devolvemos `FP · C_FP + FN · C_FN`.",
        "inicio": """
def costo(umbral):
    pred = p >= umbral
    fp = ...
    fn = ...
    return fp * C_FP + fn * C_FN

print(f"costo con umbral 0,5: {costo(0.5):,}")
""",
        "solucion": """
def costo(umbral):
    pred = p >= umbral
    fp = np.sum(pred & (y_va == 0))
    fn = np.sum(~pred & (y_va == 1))
    return fp * C_FP + fn * C_FN

print(f"costo con umbral 0,5: {costo(0.5):,}")
""",
        "comprobacion": """
assert costo(1.01) == y_va.sum() * C_FN, "si no priorizás nada, todos los urgentes son falsos negativos"
assert costo(0.0) == (y_va == 0).sum() * C_FP, "si priorizás todo, todos los no urgentes son falsos positivos"
assert costo(0.5) < costo(1.01)
""",
    }),
    ("ejercicio", {
        "consigna": """
Calculá el umbral **teórico**, p* = C_FP / (C_FP + C_FN), y el **empírico**: el de menor costo en una grilla de 0,05 a 0,95 con paso 0,01, evaluado en validación. Si las probabilidades están bien calibradas, tienen que quedar cerca.

Nunca elijas el umbral mirando el conjunto de prueba: la estimación final quedaría optimista.
""",
        "inicio": """
teorico = ...
grilla = np.arange(0.05, 0.96, 0.01)
empirico = ...
print(f"teórico {teorico:.2f} | empírico {empirico:.2f}")
""",
        "solucion": """
teorico = C_FP / (C_FP + C_FN)
grilla = np.arange(0.05, 0.96, 0.01)
empirico = grilla[np.argmin([costo(u) for u in grilla])]
print(f"teórico {teorico:.2f} | empírico {empirico:.2f}")
""",
        "comprobacion": """
assert abs(teorico - 0.20) < 1e-9
assert costo(empirico) == min(costo(u) for u in grilla), "el empírico tiene que ser el de menor costo de la grilla"
assert abs(empirico - teorico) <= 0.05, "con una logística bien calibrada, los dos umbrales quedan cerca"
""",
    }),
    ("ejercicio", {
        "consigna": "Armá el diccionario `comparacion` con una entrada por umbral (0,5 y el teórico). Cada entrada tiene `fp`, `fn`, `costo` y `exactitud`. ¿Qué pasa con la exactitud cuando bajás el umbral? ¿Y con el costo?",
        "inicio": """
comparacion = {}
for u in [0.5, teorico]:
    pred = p >= u
    comparacion[u] = {
        "fp": ...,
        "fn": ...,
        "costo": ...,
        "exactitud": ...,
    }
    print(f"umbral {u:.2f}: {comparacion[u]}")

ahorro = 1 - comparacion[teorico]["costo"] / comparacion[0.5]["costo"]
print(f"El umbral por costos ahorra {ahorro:.0%}")
""",
        "solucion": """
comparacion = {}
for u in [0.5, teorico]:
    pred = p >= u
    comparacion[u] = {
        "fp": int(np.sum(pred & (y_va == 0))),
        "fn": int(np.sum(~pred & (y_va == 1))),
        "costo": int(costo(u)),
        "exactitud": float(np.mean(pred == y_va)),
    }
    print(f"umbral {u:.2f}: {comparacion[u]}")

ahorro = 1 - comparacion[teorico]["costo"] / comparacion[0.5]["costo"]
print(f"El umbral por costos ahorra {ahorro:.0%}")
""",
        "comprobacion": """
a, b = comparacion[0.5], comparacion[teorico]
assert a["costo"] == a["fp"] * C_FP + a["fn"] * C_FN
assert b["fp"] > a["fp"] and b["fn"] < a["fn"], "bajar el umbral agrega FP y saca FN"
assert b["costo"] < a["costo"], "el umbral por costos tiene que costar menos"
assert b["exactitud"] < a["exactitud"], "optimizar costo no es optimizar exactitud"
""",
    }),
    ("md", """
**Para pensar:** si mañana la visita técnica pasa a costar $6.000, ¿qué cambia en el motor? ¿Hay que reentrenar? Calculá el nuevo umbral teórico en una celda aparte.

## La tabla de decisión

| Regla | Tipo de reclamo | Condición | Acción |
| --- | --- | --- | --- |
| R1 | Corte | 24 h o más sin servicio | `bonificar_y_visitar` |
| R2 | Facturación | Monto en disputa > $50.000 | `escalar_a_persona` |
| R3 | Facturación | Monto en disputa ≤ $50.000 | `responder_asistente` |
| R4 | Corte o lentitud | p(urgente) ≥ 0,20 | `visita_prioritaria` |
| R5 | Corte o lentitud | p(urgente) < 0,20 | `diagnostico_remoto` |

Se aplica la **primera** fila que se cumple: el orden es la política.
"""),
    ("ejercicio", {
        "consigna": "Completá `decidir(r)`. Tiene que devolver una tupla `(acción, regla)`, donde la regla empieza con su código (`\"R1: ...\"`). Devolver la regla junto con la acción es lo que después permite auditar cada decisión.",
        "inicio": """
UMBRAL = 0.20  # C_FP / (C_FP + C_FN)

def decidir(r):
    \"\"\"Devuelve (acción, regla) para un reclamo.\"\"\"
    if ...:
        return "bonificar_y_visitar", "R1: corte de 24 h o más"
    if r["tipo"] == "facturacion":
        ...
    ...

reclamos = [
    {"tipo": "corte", "horas_corte": 30, "p_urgente": 0.90},
    {"tipo": "facturacion", "monto_disputa": 80_000},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.35},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.08},
]
for r in reclamos:
    print(decidir(r))
""",
        "solucion": """
UMBRAL = 0.20  # C_FP / (C_FP + C_FN)

def decidir(r):
    \"\"\"Devuelve (acción, regla) para un reclamo.\"\"\"
    if r["tipo"] == "corte" and r["horas_corte"] >= 24:
        return "bonificar_y_visitar", "R1: corte de 24 h o más"
    if r["tipo"] == "facturacion":
        if r["monto_disputa"] > 50_000:
            return "escalar_a_persona", "R2: monto alto en disputa"
        return "responder_asistente", "R3: consulta de facturación"
    if r["p_urgente"] >= UMBRAL:
        return "visita_prioritaria", f"R4: p={r['p_urgente']:.2f}"
    return "diagnostico_remoto", f"R5: p={r['p_urgente']:.2f}"

reclamos = [
    {"tipo": "corte", "horas_corte": 30, "p_urgente": 0.90},
    {"tipo": "facturacion", "monto_disputa": 80_000},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.35},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.08},
]
for r in reclamos:
    print(decidir(r))
""",
        "comprobacion": """
acciones = [decidir(r)[0] for r in reclamos]
assert acciones == ["bonificar_y_visitar", "escalar_a_persona", "visita_prioritaria", "diagnostico_remoto"]
assert [decidir(r)[1][:2] for r in reclamos] == ["R1", "R2", "R4", "R5"]
assert decidir({"tipo": "corte", "horas_corte": 30, "p_urgente": 0.01})[0] == "bonificar_y_visitar", \\
    "R1 gana aunque el modelo dude"
""",
    }),
    ("ejercicio", {
        "consigna": """
Cada fila de la tabla necesita al menos una prueba. Completá `casos` con un reclamo que active cada regla, y `bordes` con los tres casos límite: exactamente 24 h de corte, exactamente $50.000 en disputa y p exactamente igual a 0,20. Para cada borde, poné la regla que **debería** aplicarse según la tabla.

En tu trabajo práctico, estas pruebas van en un archivo de `pytest`.
""",
        "inicio": """
casos = {
    "R1": {"tipo": "corte", "horas_corte": 48, "p_urgente": 0.5},
    "R2": ...,
    "R3": ...,
    "R4": ...,
    "R5": ...,
}
bordes = [
    ({"tipo": "corte", "horas_corte": 24, "p_urgente": 0.05}, ...),
    (..., "R3"),
    (..., ...),
]

for regla, r in casos.items():
    print(regla, decidir(r))
""",
        "solucion": """
casos = {
    "R1": {"tipo": "corte", "horas_corte": 48, "p_urgente": 0.5},
    "R2": {"tipo": "facturacion", "monto_disputa": 120_000},
    "R3": {"tipo": "facturacion", "monto_disputa": 8_000},
    "R4": {"tipo": "corte", "horas_corte": 3, "p_urgente": 0.60},
    "R5": {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.10},
}
bordes = [
    ({"tipo": "corte", "horas_corte": 24, "p_urgente": 0.05}, "R1"),
    ({"tipo": "facturacion", "monto_disputa": 50_000}, "R3"),
    ({"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.20}, "R4"),
]

for regla, r in casos.items():
    print(regla, decidir(r))
""",
        "comprobacion": """
assert set(casos) == {"R1", "R2", "R3", "R4", "R5"}
for regla, r in casos.items():
    assert decidir(r)[1].startswith(regla), f"el caso de {regla} activa {decidir(r)[1]}"
assert [esperada for _, esperada in bordes] == ["R1", "R3", "R4"], "revisá los >= y > de la tabla"
for r, esperada in bordes:
    assert decidir(r)[1].startswith(esperada)
# Cobertura: mil reclamos al azar, todos tienen que recibir una acción conocida
rng = np.random.default_rng(1)
validas = {"bonificar_y_visitar", "escalar_a_persona", "responder_asistente", "visita_prioritaria", "diagnostico_remoto"}
for _ in range(1000):
    r = {"tipo": rng.choice(["corte", "lentitud", "facturacion"]), "horas_corte": rng.uniform(0, 72),
         "p_urgente": rng.random(), "monto_disputa": rng.uniform(0, 100_000)}
    assert decidir(r)[0] in validas
""",
    }),
    ("md", """
## Asignar visitas a técnicos

Tres técnicos, cinco visitas y un tope de dos visitas por turno. Planteamos programación lineal con una variable x_ij por par técnico-visita, aplanada en un vector de 15 posiciones: `x[i*V + j]`.

- Objetivo: minimizar Σ t_ij · x_ij.
- Cada visita la atiende un solo técnico: Σ_i x_ij = 1 (igualdad).
- Cada técnico hace a lo sumo 2: Σ_j x_ij ≤ 2 (desigualdad).

`np.kron` arma estas matrices sin escribir filas a mano. Probá en una celda aparte qué devuelve `np.kron(np.ones(2), np.eye(3))` y `np.kron(np.eye(2), np.ones(3))`.
"""),
    ("ejercicio", {
        "consigna": "Completá `A_eq` (cada visita, un técnico) y `A_ub` (tope por técnico) y resolvé con `linprog` usando el método `highs`. Después convertí `res.x` en una matriz entera de T × V.",
        "inicio": """
from scipy.optimize import linprog

tecnicos = ["Ana", "Beto", "Caro"]
visitas = ["V1", "V2", "V3", "V4", "V5"]
minutos = np.array([[20, 35, 50, 15, 40],    # Ana
                    [30, 10, 25, 45, 20],    # Beto
                    [45, 30, 15, 35, 25]])   # Caro
T, V = minutos.shape
CAPACIDAD = 2

A_eq = ...                                   # V filas, T*V columnas
A_ub = ...                                   # T filas, T*V columnas
res = linprog(minutos.ravel(), A_ub=A_ub, b_ub=[CAPACIDAD] * T,
              A_eq=A_eq, b_eq=np.ones(V), bounds=(0, 1), method="highs")

x = ...
for i, nombre in enumerate(tecnicos):
    print(nombre, [visitas[j] for j in np.flatnonzero(x[i])])
print("minutos totales:", res.fun)
""",
        "solucion": """
from scipy.optimize import linprog

tecnicos = ["Ana", "Beto", "Caro"]
visitas = ["V1", "V2", "V3", "V4", "V5"]
minutos = np.array([[20, 35, 50, 15, 40],    # Ana
                    [30, 10, 25, 45, 20],    # Beto
                    [45, 30, 15, 35, 25]])   # Caro
T, V = minutos.shape
CAPACIDAD = 2

A_eq = np.kron(np.ones(T), np.eye(V))        # V filas, T*V columnas
A_ub = np.kron(np.eye(T), np.ones(V))        # T filas, T*V columnas
res = linprog(minutos.ravel(), A_ub=A_ub, b_ub=[CAPACIDAD] * T,
              A_eq=A_eq, b_eq=np.ones(V), bounds=(0, 1), method="highs")

x = res.x.reshape(T, V).round().astype(int)
for i, nombre in enumerate(tecnicos):
    print(nombre, [visitas[j] for j in np.flatnonzero(x[i])])
print("minutos totales:", res.fun)
""",
        "comprobacion": """
assert A_eq.shape == (V, T * V) and A_ub.shape == (T, T * V)
assert res.success
assert (x.sum(axis=0) == 1).all(), "cada visita tiene que tener exactamente un técnico"
assert (x.sum(axis=1) <= CAPACIDAD).all(), "ningún técnico puede superar su capacidad"
assert round(res.fun) == 80 and (x * minutos).sum() == 80
""",
    }),
    ("md", """
## Antes de irte

- Si Caro no puede hacer V4 (por ejemplo, porque no tiene la herramienta), ¿cómo lo agregás al modelo? Pista: cambiá `bounds` para esa variable.
- Si agregás reglas que rompen la estructura, como dos visitas que no pueden ir juntas, usá `scipy.optimize.milp` con variables enteras.
- Adaptá el motor al dominio de tu trabajo práctico: tu matriz de costos, tu umbral y tu tabla de decisión con una prueba por fila. Lo vamos a extender la próxima clase con la zona gris, el registro y SHAP.
"""),
]
