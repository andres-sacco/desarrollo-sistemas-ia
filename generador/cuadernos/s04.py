TITULO = "Razonamiento bajo incertidumbre y redes bayesianas"

DEMO = [
    ("md", """
## 1. Bayes: la evidencia mueve la creencia, pero el punto de partida importa

En la clase calculamos que, con una falla a priori del 2%, un reporte de corte lleva la probabilidad de falla al 26,9%. ¿Qué pasa si cambia la probabilidad a priori? ¿Y si reportan varios clientes de la misma zona?

Supuesto: dada la falla (o su ausencia), los reportes de distintos clientes son independientes. Es la estructura de **causa común** de la clase.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

P_C_F, P_C_NOF = 0.90, 0.05          # P(reporte | falla) y P(reporte | sin falla)

def posterior(prior, k=1):
    \"\"\"P(F | k reportes), con reportes independientes dada F.\"\"\"
    a = P_C_F ** k * prior
    b = P_C_NOF ** k * (1 - prior)
    return a / (a + b)

priors = np.linspace(0.001, 0.5, 200)
fig, ejes = plt.subplots(1, 2, figsize=(10, 3.4))
for k in [1, 2, 3]:
    ejes[0].plot(priors * 100, posterior(priors, k), label=f"{k} reporte(s)")
ejes[0].axvline(2, color="gray", linestyle=":")
ejes[0].set_xlabel("P(F) a priori (%)"); ejes[0].set_ylabel("P(F | reportes)")
ejes[0].set_title("Mismo reporte, distinto punto de partida"); ejes[0].legend()

ks = np.arange(0, 6)
ejes[1].bar(ks, posterior(0.02, ks), color="#48a")
for k, p in zip(ks, posterior(0.02, ks)):
    ejes[1].text(k, p + 0.02, f"{p:.2f}", ha="center")
ejes[1].set_xlabel("Clientes que reportan corte"); ejes[1].set_ylim(0, 1.1)
ejes[1].set_title("Con P(F) = 2%, cada reporte suma evidencia")
plt.tight_layout(); plt.show()
print(f"Un reporte: {posterior(0.02):.3f} · dos: {posterior(0.02, 2):.3f} · tres: {posterior(0.02, 3):.3f}")
"""),
    ("md", """
**Para preguntar al curso:**

- ¿Por qué un solo reporte no alcanza para mandar una cuadrilla? (La falla es rara: la mayoría de los reportes vienen de problemas en el domicilio.)
- ¿Por qué el segundo reporte mueve tanto la creencia? ¿Qué pasaría si los dos reportes fueran del **mismo** cliente? (Se rompe el supuesto de independencia.)
"""),
    ("md", """
## 2. Explicar por descarte: el colisionador

Lluvia y obra vial son independientes: que llueva no dice nada sobre si hay una obra. Las dos causan fallas. ¿Qué pasa con la creencia en la lluvia cuando sabemos que hubo una falla? ¿Y cuando además sabemos que hubo una obra?

Lo calculamos por enumeración: armamos la tabla conjunta completa y sumamos.
"""),
    ("code", """
import itertools
import pandas as pd

P_L, P_O = 0.20, 0.10
P_F = {(0, 0): 0.02, (1, 0): 0.10, (0, 1): 0.30, (1, 1): 0.40}    # P(F = sí | Lluvia, Obra)

filas = []
for l, o, f in itertools.product([0, 1], repeat=3):
    pf = P_F[(l, o)] if f else 1 - P_F[(l, o)]
    filas.append({"Lluvia": l, "Obra": o, "Falla": f,
                  "p": (P_L if l else 1 - P_L) * (P_O if o else 1 - P_O) * pf})
conj = pd.DataFrame(filas)

def prob(var, **evidencia):
    d = conj
    for k, v in evidencia.items():
        d = d[d[k] == v]
    return d.loc[d[var] == 1, "p"].sum() / d["p"].sum()

casos = {
    "Sin evidencia": prob("Lluvia"),
    "Sabiendo que hubo obra": prob("Lluvia", Obra=1),
    "Hubo falla": prob("Lluvia", Falla=1),
    "Hubo falla y obra": prob("Lluvia", Falla=1, Obra=1),
}
plt.figure(figsize=(7, 3))
plt.barh(list(casos), list(casos.values()), color=["#9bb", "#9bb", "#48a", "#c55"])
for i, v in enumerate(casos.values()):
    plt.text(v + 0.01, i, f"{v:.3f}", va="center")
plt.xlabel("P(Lluvia = sí | evidencia)"); plt.xlim(0, 0.6); plt.gca().invert_yaxis()
plt.title("La obra 'explica' la falla y la lluvia pierde credibilidad")
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- Sin saber de la falla, enterarse de la obra no cambia nada: 0,20 y 0,20. Son independientes.
- Saber que hubo falla sube la lluvia. Pero si además sabemos que hubo una obra, la falla ya tiene explicación y la lluvia baja.
- Una regla SI-ENTONCES no hace este razonamiento entre causas. Una red bayesiana, sí.
"""),
    ("md", """
## 3. Factores de certeza y lógica difusa

Dos alternativas que vimos en la teoría. Los **factores de certeza** combinan la confianza de reglas que apoyan la misma conclusión. La **lógica difusa** asigna a cada valor un grado de pertenencia a conceptos vagos, como "lento".
"""),
    ("code", """
def combinar_cf(cf1, cf2):
    \"\"\"Dos reglas a favor de la misma conclusión (MYCIN).\"\"\"
    return cf1 + cf2 * (1 - cf1)

print("R(módem bien y sin servicio) 0,6 + R(vecinos sin servicio) 0,5 =", combinar_cf(0.6, 0.5))
cf = 0
for i in range(1, 6):
    cf = combinar_cf(cf, 0.3)
    print(f"{i} reglas débiles de 0,3 -> {cf:.2f}")
"""),
    ("code", """
x = np.linspace(0, 100, 501)
lento = np.interp(x, [0, 30, 60, 100], [1, 1, 0, 0])
aceptable = np.interp(x, [0, 30, 60, 90, 100], [0, 0, 1, 0, 0])
bueno = np.interp(x, [0, 60, 90, 100], [0, 0, 1, 1])

plt.figure(figsize=(7, 3))
for y, nombre in [(lento, "Lento"), (aceptable, "Aceptable"), (bueno, "Bueno")]:
    plt.plot(x, y, label=nombre)
plt.axvline(45, color="gray", linestyle="--")
plt.xlabel("Velocidad medida (% de la contratada)"); plt.ylabel("Grado de pertenencia")
plt.title("Una conexión al 45% es lenta y aceptable a la vez"); plt.legend(); plt.tight_layout(); plt.show()
print("A 45%: lento", np.interp(45, x, lento), "· aceptable", np.interp(45, x, aceptable), "· bueno", np.interp(45, x, bueno))
"""),
    ("md", """
**Para preguntar al curso:**

- Cinco reglas débiles de 0,3 dan una certeza de 0,83. ¿Es razonable si las cinco reglas miran el mismo síntoma? (Los factores de certeza suponen reglas independientes y no lo verifican.)
- El grado 0,5 de "lento", ¿es una probabilidad del 50% de que la conexión sea lenta? (No: mide qué tan bien encaja el valor en el concepto. No hay nada incierto en que la velocidad sea 45%.)
"""),
]

GUIA = [
    ("md", """
En este laboratorio construimos la red de la clase, **Lluvia → Falla de red → Corte reportado**, y comprobamos que pgmpy da los mismos números que calculamos a mano. Después estimamos las mismas probabilidades por muestreo.

| Nodo | Tabla |
| --- | --- |
| Lluvia | P(L = sí) = 0,20 |
| Falla | P(F = sí \\| L = sí) = 0,10 · P(F = sí \\| L = no) = 0,02 |
| Corte | P(C = sí \\| F = sí) = 0,90 · P(C = sí \\| F = no) = 0,05 |

> En versiones recientes de pgmpy, la clase se llama `DiscreteBayesianNetwork`. En versiones anteriores se llamaba `BayesianNetwork`: si ves un error de importación, revisá la versión instalada.
"""),
    ("code", """
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import itertools
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)      # avisos de pgmpy sobre nombres que cambian
warnings.filterwarnings("ignore", message="IProgress not found")

P_L = 0.20
P_F_DADO_L = {"si": 0.10, "no": 0.02}          # P(F = sí | Lluvia)
P_C_DADO_F = {"si": 0.90, "no": 0.05}          # P(C = sí | Falla)
"""),
    ("ejercicio", {
        "consigna": "Escribí `bayes(prior, p_e_h, p_e_nh)`, que devuelve P(H | E) a partir de P(H), P(E | H) y P(E | ¬H). Usala para la cuenta de la clase: falla a priori del 2%, reporte de corte con probabilidad 0,90 si hay falla y 0,05 si no.",
        "inicio": """
def bayes(prior, p_e_h, p_e_nh):
    p_e = ...                       # probabilidad total de la evidencia
    return ...

print(round(bayes(0.02, 0.90, 0.05), 3))
""",
        "solucion": """
def bayes(prior, p_e_h, p_e_nh):
    p_e = p_e_h * prior + p_e_nh * (1 - prior)      # probabilidad total de la evidencia
    return p_e_h * prior / p_e

print(round(bayes(0.02, 0.90, 0.05), 3))
""",
        "comprobacion": """
assert abs(bayes(0.02, 0.90, 0.05) - 0.018 / 0.067) < 1e-9
assert abs(bayes(0.5, 0.8, 0.8) - 0.5) < 1e-9, "si la evidencia es igual de probable con y sin H, no cambia nada"
assert bayes(0.02, 0.90, 0.05) < 0.90, "no confundas P(F | C) con P(C | F)"
""",
    }),
    ("ejercicio", {
        "consigna": """
**Inferencia por enumeración.** Escribí `conjunta()`, que devuelve un `DataFrame` con las 8 combinaciones de `Lluvia`, `Falla` y `Corte` (valores `"si"` / `"no"`) y una columna `p` con P(L) · P(F | L) · P(C | F). Después escribí `consulta(conj, var, evidencia)`, que devuelve P(var = sí | evidencia): filtrá las filas compatibles con la evidencia, sumá las que tienen `var = "si"` y normalizá.
""",
        "inicio": """
def conjunta():
    filas = []
    for l, f, c in itertools.product(["no", "si"], repeat=3):
        p_l = ...
        p_f = ...
        p_c = ...
        filas.append({"Lluvia": l, "Falla": f, "Corte": c, "p": p_l * p_f * p_c})
    return pd.DataFrame(filas)

def consulta(conj, var, evidencia):
    d = conj
    for k, v in evidencia.items():
        ...
    return ...

conj = conjunta()
print(conj)
print("P(F | C) =", round(consulta(conj, "Falla", {"Corte": "si"}), 3))
""",
        "solucion": """
def conjunta():
    filas = []
    for l, f, c in itertools.product(["no", "si"], repeat=3):
        p_l = P_L if l == "si" else 1 - P_L
        p_f = P_F_DADO_L[l] if f == "si" else 1 - P_F_DADO_L[l]
        p_c = P_C_DADO_F[f] if c == "si" else 1 - P_C_DADO_F[f]
        filas.append({"Lluvia": l, "Falla": f, "Corte": c, "p": p_l * p_f * p_c})
    return pd.DataFrame(filas)

def consulta(conj, var, evidencia):
    d = conj
    for k, v in evidencia.items():
        d = d[d[k] == v]
    return d.loc[d[var] == "si", "p"].sum() / d["p"].sum()

conj = conjunta()
print(conj)
print("P(F | C) =", round(consulta(conj, "Falla", {"Corte": "si"}), 3))
""",
        "comprobacion": """
assert len(conj) == 8 and abs(conj["p"].sum() - 1) < 1e-9, "la conjunta tiene que sumar 1"
assert abs(conj.loc[conj.Corte == "si", "p"].sum() - 0.0806) < 1e-9, "P(C = sí) es 0,0806"
assert abs(consulta(conj, "Falla", {"Corte": "si"}) - 0.0324 / 0.0806) < 1e-9
assert round(consulta(conj, "Falla", {"Corte": "si", "Lluvia": "si"}), 3) == 0.667
assert round(consulta(conj, "Lluvia", {"Corte": "si"}), 3) == 0.335
""",
    }),
    ("ejercicio", {
        "consigna": """
Armá la red en pgmpy. Cada `TabularCPD` tiene **una fila por estado de la variable** y **una columna por estado del padre**, en el orden de `state_names` (`["no", "si"]`). Cada columna suma 1. Completá las tablas de `Falla` y `Corte`.
""",
        "inicio": """
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

red = DiscreteBayesianNetwork([("Lluvia", "Falla"), ("Falla", "Corte")])
E = ["no", "si"]                    # estados de las tres variables

cpd_l = TabularCPD("Lluvia", 2, [[0.8], [0.2]], state_names={"Lluvia": E})
cpd_f = TabularCPD("Falla", 2,
                   ...,              # filas: Falla=no, Falla=si · columnas: Lluvia=no, Lluvia=si
                   evidence=["Lluvia"], evidence_card=[2],
                   state_names={"Falla": E, "Lluvia": E})
cpd_c = ...

red.add_cpds(cpd_l, cpd_f, cpd_c)
print(red.check_model())            # True si las tablas son válidas
""",
        "solucion": """
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

red = DiscreteBayesianNetwork([("Lluvia", "Falla"), ("Falla", "Corte")])
E = ["no", "si"]                    # estados de las tres variables

cpd_l = TabularCPD("Lluvia", 2, [[0.8], [0.2]], state_names={"Lluvia": E})
cpd_f = TabularCPD("Falla", 2,
                   [[0.98, 0.90],    # Falla=no | Lluvia=no, Lluvia=si
                    [0.02, 0.10]],   # Falla=si | Lluvia=no, Lluvia=si
                   evidence=["Lluvia"], evidence_card=[2],
                   state_names={"Falla": E, "Lluvia": E})
cpd_c = TabularCPD("Corte", 2,
                   [[0.95, 0.10],    # Corte=no | Falla=no, Falla=si
                    [0.05, 0.90]],   # Corte=si | Falla=no, Falla=si
                   evidence=["Falla"], evidence_card=[2],
                   state_names={"Corte": E, "Falla": E})

red.add_cpds(cpd_l, cpd_f, cpd_c)
print(red.check_model())            # True si las tablas son válidas
""",
        "comprobacion": """
assert red.check_model()
assert np.allclose(red.get_cpds("Falla").values, [[0.98, 0.90], [0.02, 0.10]]), "¿trasponiste la tabla de Falla?"
assert np.allclose(red.get_cpds("Corte").values, [[0.95, 0.10], [0.05, 0.90]]), "¿trasponiste la tabla de Corte?"
""",
    }),
    ("ejercicio", {
        "consigna": "Consultá la red con **eliminación de variables** (`VariableElimination`). Para cada consulta de la lista, guardá en el diccionario `resultados` la probabilidad de que la variable valga `\"si\"`. Usá `inf.query([var], evidence=ev, show_progress=False)` y `get_value`. Los resultados tienen que coincidir con la enumeración del ejercicio 2.",
        "inicio": """
from pgmpy.inference import VariableElimination

inf = VariableElimination(red)
consultas = [
    ("Falla", {"Corte": "si"}),
    ("Falla", {"Corte": "si", "Lluvia": "si"}),
    ("Lluvia", {"Corte": "si"}),
]
resultados = {}
for var, ev in consultas:
    ...
    print(f"P({var}=si | {ev}) = {resultados[(var, str(ev))]:.3f}")
""",
        "solucion": """
from pgmpy.inference import VariableElimination

inf = VariableElimination(red)
consultas = [
    ("Falla", {"Corte": "si"}),
    ("Falla", {"Corte": "si", "Lluvia": "si"}),
    ("Lluvia", {"Corte": "si"}),
]
resultados = {}
for var, ev in consultas:
    q = inf.query([var], evidence=ev, show_progress=False)
    resultados[(var, str(ev))] = q.get_value(**{var: "si"})
    print(f"P({var}=si | {ev}) = {resultados[(var, str(ev))]:.3f}")
""",
        "comprobacion": """
for var, ev in consultas:
    assert abs(resultados[(var, str(ev))] - consulta(conj, var, ev)) < 1e-9, f"no coincide con la enumeración: {var} {ev}"
assert [round(v, 3) for v in resultados.values()] == [0.402, 0.667, 0.335]
""",
    }),
    ("ejercicio", {
        "consigna": """
**Muestreo por rechazo.** Escribí `muestrear(n, rng)`, que genera `n` escenarios siguiendo la red de padres a hijos y devuelve tres arreglos booleanos: `lluvia`, `falla`, `corte`. Usá `np.where` para elegir la probabilidad que corresponde a cada padre. Después estimá P(Falla | Corte) quedándote solo con las muestras con corte, para distintos `n`, y graficá la convergencia.
""",
        "inicio": """
def muestrear(n, rng):
    \"\"\"Genera n escenarios siguiendo la red, de padres a hijos.\"\"\"
    lluvia = rng.random(n) < 0.20
    falla = ...
    corte = ...
    return lluvia, falla, corte

rng = np.random.default_rng(7)
tamaños = [100, 300, 1_000, 3_000, 10_000, 30_000, 100_000]
estimaciones = []
for n in tamaños:
    lluvia, falla, corte = muestrear(n, rng)
    estimado = ...                                  # descartá las muestras sin corte
    estimaciones.append(estimado)
    print(f"n={n:>7,}  aceptadas={corte.sum():>6,}  P(Falla | Corte) ≈ {estimado:.3f}")

plt.figure(figsize=(6, 3))
plt.semilogx(tamaños, estimaciones, marker="o", label="Rechazo")
plt.axhline(0.402, color="gray", linestyle="--", label="Exacto")
plt.xlabel("Escenarios generados"); plt.ylabel("P(Falla | Corte)"); plt.legend(); plt.tight_layout(); plt.show()
""",
        "solucion": """
def muestrear(n, rng):
    \"\"\"Genera n escenarios siguiendo la red, de padres a hijos.\"\"\"
    lluvia = rng.random(n) < 0.20
    falla = rng.random(n) < np.where(lluvia, 0.10, 0.02)
    corte = rng.random(n) < np.where(falla, 0.90, 0.05)
    return lluvia, falla, corte

rng = np.random.default_rng(7)
tamaños = [100, 300, 1_000, 3_000, 10_000, 30_000, 100_000]
estimaciones = []
for n in tamaños:
    lluvia, falla, corte = muestrear(n, rng)
    estimado = falla[corte].mean()                  # descartá las muestras sin corte
    estimaciones.append(estimado)
    print(f"n={n:>7,}  aceptadas={corte.sum():>6,}  P(Falla | Corte) ≈ {estimado:.3f}")

plt.figure(figsize=(6, 3))
plt.semilogx(tamaños, estimaciones, marker="o", label="Rechazo")
plt.axhline(0.402, color="gray", linestyle="--", label="Exacto")
plt.xlabel("Escenarios generados"); plt.ylabel("P(Falla | Corte)"); plt.legend(); plt.tight_layout(); plt.show()
""",
        "comprobacion": """
l, f, c = muestrear(200_000, np.random.default_rng(0))
assert abs(l.mean() - 0.20) < 0.01 and abs(c.mean() - 0.0806) < 0.005
assert abs(f[l].mean() - 0.10) < 0.01 and abs(f[~l].mean() - 0.02) < 0.005, "revisá P(F | L)"
assert abs(f[c].mean() - 0.402) < 0.015
assert abs(estimaciones[-1] - 0.402) < 0.015
""",
    }),
    ("ejercicio", {
        "consigna": """
El muestreo por rechazo descarta más del 90% de las muestras. La **ponderación por verosimilitud** no descarta nada: sortea solo las variables no observadas (Lluvia y Falla), y le da a cada muestra un peso igual a la probabilidad de la evidencia, P(Corte = sí | Falla). La estimación es la suma de los pesos de las muestras con falla, dividida por la suma de todos los pesos.

Escribí `ponderacion(n, rng)` y compará la dispersión de los dos métodos repitiendo cada uno 300 veces con `n = 1000`.
""",
        "inicio": """
def rechazo(n, rng):
    lluvia, falla, corte = muestrear(n, rng)
    return falla[corte].mean()

def ponderacion(n, rng):
    lluvia = rng.random(n) < 0.20
    falla = ...
    peso = ...                        # P(Corte = sí | Falla) de cada muestra
    return ...

rng = np.random.default_rng(11)
r = np.array([rechazo(1000, rng) for _ in range(300)])
w = np.array([ponderacion(1000, rng) for _ in range(300)])
print(f"Rechazo:     media {r.mean():.3f} · desvío {r.std():.3f}")
print(f"Ponderación: media {w.mean():.3f} · desvío {w.std():.3f}")
""",
        "solucion": """
def rechazo(n, rng):
    lluvia, falla, corte = muestrear(n, rng)
    return falla[corte].mean()

def ponderacion(n, rng):
    lluvia = rng.random(n) < 0.20
    falla = rng.random(n) < np.where(lluvia, 0.10, 0.02)
    peso = np.where(falla, 0.90, 0.05)          # P(Corte = sí | Falla) de cada muestra
    return (peso * falla).sum() / peso.sum()

rng = np.random.default_rng(11)
r = np.array([rechazo(1000, rng) for _ in range(300)])
w = np.array([ponderacion(1000, rng) for _ in range(300)])
print(f"Rechazo:     media {r.mean():.3f} · desvío {r.std():.3f}")
print(f"Ponderación: media {w.mean():.3f} · desvío {w.std():.3f}")
""",
        "comprobacion": """
assert abs(ponderacion(200_000, np.random.default_rng(1)) - 0.402) < 0.01
assert abs(w.mean() - 0.402) < 0.01
assert w.std() < r.std(), "con la misma cantidad de muestras, la ponderación tendría que variar menos"
""",
    }),
    ("ejercicio", {
        "consigna": """
En el TP, las tablas de la red no se inventan: se estiman con datos. Simulamos un registro de 5.000 días de una zona de Conecta (en tu dominio, serían datos reales). Estimá P(Falla | Lluvia) contando frecuencias con `pd.crosstab(..., normalize="index")` y guardá en `p_f_dado_l` un diccionario con P(Falla = sí | Lluvia = no) y P(Falla = sí | Lluvia = sí).
""",
        "inicio": """
l, f, c = muestrear(5000, np.random.default_rng(2026))
registro = pd.DataFrame({"Lluvia": np.where(l, "si", "no"), "Falla": np.where(f, "si", "no"),
                         "Corte": np.where(c, "si", "no")})

tabla = ...
print(tabla.round(3))
p_f_dado_l = {"no": ..., "si": ...}
""",
        "solucion": """
l, f, c = muestrear(5000, np.random.default_rng(2026))
registro = pd.DataFrame({"Lluvia": np.where(l, "si", "no"), "Falla": np.where(f, "si", "no"),
                         "Corte": np.where(c, "si", "no")})

tabla = pd.crosstab(registro["Lluvia"], registro["Falla"], normalize="index")
print(tabla.round(3))
p_f_dado_l = {"no": tabla.loc["no", "si"], "si": tabla.loc["si", "si"]}
""",
        "comprobacion": """
assert abs(p_f_dado_l["no"] - (registro[registro.Lluvia == "no"].Falla == "si").mean()) < 1e-9
assert abs(p_f_dado_l["si"] - 0.10) < 0.03 and abs(p_f_dado_l["no"] - 0.02) < 0.01
assert np.allclose(tabla.sum(axis=1), 1), "cada fila tiene que sumar 1"
""",
    }),
    ("md", """
## Para entregar / para pensar

- **La trampa de la tabla traspuesta.** Armá una `cpd_c` con las columnas cambiadas de lugar (`[[0.10, 0.95], [0.90, 0.05]]`). ¿La detecta `check_model`? ¿Qué devuelve ahora P(Falla | Corte)? ¿Cómo te darías cuenta sin la cuenta a mano?
- Con 5.000 días, la estimación de P(Falla | Lluvia = sí) se apoya en unos mil días de lluvia y unas cien fallas. ¿Qué pasa con la tabla de Corte si en tus datos casi nunca hay falla?
- Para la Entrega 2: si tu dominio tiene causas inciertas, dibujá una red de 3 a 5 nodos con flechas causales y estimá sus tablas con datos. pgmpy tiene estimadores para eso (`MaximumLikelihoodEstimator`, `BayesianEstimator`).
"""),
]
