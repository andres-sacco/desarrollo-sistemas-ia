TITULO = "Definición del problema, requisitos, métricas e IA responsable"

DEMO = [
    ("md", """
## 1. La accuracy depende de cuántos críticos hay

En la diapositiva vimos 1.000 reclamos con 50 críticos: el modelo que nunca predice "crítico" saca 95% de accuracy y el modelo B, que detecta 40 de 50, saca 91%. ¿Pasa siempre? Variamos la proporción de reclamos críticos y dejamos fijo el comportamiento de los dos modelos.

**Qué mirar:** en qué punto se cruzan las curvas.
"""),
    ("code", """
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

prevalencia = np.linspace(0.01, 0.40, 100)        # proporción de reclamos críticos
RECALL_B, FALSAS_ALARMAS_B = 40 / 50, 80 / 950      # los números de la diapositiva

acc_base = 1 - prevalencia                        # acierta todos los normales y ningún crítico
acc_b = RECALL_B * prevalencia + (1 - FALSAS_ALARMAS_B) * (1 - prevalencia)
cruce = prevalencia[np.argmax(acc_b > acc_base)]

plt.figure(figsize=(7, 3.2))
plt.plot(prevalencia * 100, acc_base, label="Nunca predice crítico (recall 0)")
plt.plot(prevalencia * 100, acc_b, label="Modelo B (recall 0,80)")
plt.axvline(5, color="gray", linestyle=":", label="Conecta: 5% de críticos")
plt.axvline(cruce * 100, color="gray", linestyle="--", label=f"Cruce: {cruce:.1%}")
plt.xlabel("Reclamos críticos (%)"); plt.ylabel("Accuracy")
plt.title("La accuracy premia al modelo inútil cuando la clase es rara")
plt.legend(fontsize=8); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para preguntar al curso:** ¿cuál de los dos modelos querrían en producción con 5% de críticos? ¿Cambia la respuesta si los críticos fueran el 30%?

La accuracy mezcla los dos errores y los pesa por la frecuencia de cada clase. Con clases desbalanceadas, el error raro casi no cuenta, aunque sea el más caro.
"""),
    ("md", """
## 2. Recall, precisión y la métrica de resguardo

Un modelo no da "crítico / no crítico": da un puntaje, y nosotros elegimos el umbral. Bajar el umbral sube el recall, pero también la cantidad de reclamos marcados que un supervisor tiene que revisar. Esa proporción es una **métrica de resguardo**: en Conecta no puede pasar del 15%.
"""),
    ("code", """
rng = np.random.default_rng(1)
n = 5000
critico = rng.random(n) < 0.05
puntaje = rng.normal(np.where(critico, 1.8, 0.0), 1.0)   # los críticos puntúan más alto, con solapamiento

umbrales = np.linspace(-1, 4, 200)
recall = np.array([(puntaje[critico] >= u).mean() for u in umbrales])
precision = np.array([critico[puntaje >= u].mean() if (puntaje >= u).any() else np.nan for u in umbrales])
marcados = np.array([(puntaje >= u).mean() for u in umbrales])

permitidos = marcados <= 0.15
elegido = umbrales[permitidos][0]                      # el umbral más bajo que respeta el resguardo
i = np.where(umbrales == elegido)[0][0]

plt.figure(figsize=(7, 3.5))
plt.plot(umbrales, recall, label="Recall de críticos")
plt.plot(umbrales, precision, label="Precisión")
plt.plot(umbrales, marcados, label="Reclamos marcados (revisa un supervisor)")
plt.axhline(0.15, color="gray", linestyle=":")
plt.axvline(elegido, color="black", linestyle="--", label=f"Umbral elegido: {elegido:.2f}")
plt.xlabel("Umbral sobre el puntaje"); plt.ylim(0, 1.02)
plt.title("Cada umbral es una decisión de negocio")
plt.legend(fontsize=8); plt.tight_layout(); plt.show()
print(f"Con el umbral {elegido:.2f}: recall {recall[i]:.2f}, precisión {precision[i]:.2f}, marcados {marcados[i]:.1%}")
"""),
    ("md", """
**Para comentar en clase:**

- Con un umbral muy bajo el recall llega a 1, pero se marca casi todo: el resguardo explota.
- La precisión es baja en todo el rango útil: la mayoría de los marcados no son críticos. ¿Es aceptable? Depende de cuánto cuesta revisar un reclamo frente a cuánto cuesta dejar pasar un corte.
- La métrica técnica (recall) se optimiza **dentro** del límite que pone la de resguardo.
"""),
    ("md", """
## 3. Un buen promedio puede esconder un sesgo

En la zona rural, los clientes reclaman menos por la app y llaman menos veces. Si el puntaje usa la cantidad de reclamos previos, sus cortes parecen menos urgentes. Medimos el recall global y el recall por zona con el mismo umbral.
"""),
    ("code", """
rng = np.random.default_rng(2)
zonas = rng.choice(["Centro", "Norte", "Rural"], size=n, p=[0.6, 0.3, 0.1])
critico = rng.random(n) < 0.05
reclamos_previos = rng.poisson(np.where(critico, 4.0, 0.8) * np.where(zonas == "Rural", 0.4, 1.0))
puntaje = reclamos_previos + rng.normal(0, 0.7, n)
marcado = puntaje >= 2.5

df = pd.DataFrame({"zona": zonas, "critico": critico, "marcado": marcado})
global_ = df.loc[df.critico, "marcado"].mean()
por_zona = df[df.critico].groupby("zona")["marcado"].mean()

plt.figure(figsize=(6, 3))
plt.bar(por_zona.index, por_zona.values, color=["#48a", "#48a", "#c55"])
plt.axhline(global_, color="black", linestyle="--", label=f"Recall global: {global_:.2f}")
plt.ylabel("Recall de críticos"); plt.ylim(0, 1)
plt.title("El mismo umbral, distinto trato por zona")
plt.legend(); plt.tight_layout(); plt.show()
print(por_zona.round(2))
"""),
    ("md", """
**Para preguntar al curso:**

- ¿El modelo "discrimina" a la zona rural? Nadie le pasó la zona como dato.
- ¿Qué haría falta para detectarlo en producción? (Medir por grupo, no solo el promedio.)
- ¿Cómo lo corregirían? (Otra característica, un umbral por zona, una regla que suba la prioridad, revisar los datos de entrenamiento.)

Este control va a la sección de riesgos de la Entrega 1.
"""),
]

GUIA = [
    ("md", """
En este laboratorio pasamos de la definición de Conecta a métricas que se pueden calcular con código. Todos los datos son simulados con semilla fija, así que los resultados son iguales en cualquier máquina.

Al final, repetís el análisis con el dominio de tu grupo: es la base de la Entrega 1.
"""),
    ("ejercicio", {
        "consigna": """
Completá la definición del problema de Conecta en cinco respuestas. Usá la diapositiva "¿Qué problema resolvemos?" como guía. El criterio de éxito tiene que tener un número: "que mejore la atención" no sirve.
""",
        "inicio": """
problema = {
    "situacion": "Miles de reclamos por día; los críticos esperan en la misma cola que el resto",
    "decision": ...,
    "usuarios": ...,
    "exito": ...,
    "restricciones": ...,
}
for clave, valor in problema.items():
    print(f"{clave:14s} {valor}")
""",
        "solucion": """
problema = {
    "situacion": "Miles de reclamos por día; los críticos esperan en la misma cola que el resto",
    "decision": "Qué prioridad recibe cada reclamo y quién lo atiende",
    "usuarios": "Operadores del centro de atención y sus supervisores",
    "exito": "Que los reclamos críticos se atiendan en menos de 4 horas",
    "restricciones": "Sin sumar personal, con datos personales protegidos",
}
for clave, valor in problema.items():
    print(f"{clave:14s} {valor}")
""",
        "comprobacion": """
assert set(problema) == {"situacion", "decision", "usuarios", "exito", "restricciones"}
assert all(isinstance(v, str) and len(v) > 10 for v in problema.values()), "completá todas las respuestas con texto"
assert any(c.isdigit() for c in problema["exito"]), "el éxito tiene que tener un número que se pueda medir"
""",
    }),
    ("md", """
## Métricas de negocio

Simulamos mil reclamos de marzo de 2026. Los tiempos de resolución siguen una distribución gamma, que tiene cola larga como los tiempos reales.
"""),
    ("code", """
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "cliente": rng.integers(1, 2000, n),
    "fecha": pd.Timestamp("2026-03-01") + pd.to_timedelta(rng.integers(0, 30 * 24, n), unit="h"),
    "horas_resolucion": rng.gamma(2.0, 12.0, n),
})
df.head()
"""),
    ("ejercicio", {
        "consigna": """
Escribí `metricas_negocio(df)`, que devuelve un diccionario con:

- `media`: tiempo de resolución medio, en horas;
- `p90`: percentil 90 del tiempo de resolución;
- `repetidos`: proporción de reclamos en los que **el mismo cliente vuelve a reclamar dentro de los 7 días**.

Para los repetidos, ordená por cliente y fecha, y usá `groupby("cliente")["fecha"].shift(-1)` para traer el reclamo siguiente del mismo cliente. Si no hay siguiente, el reclamo no es repetido.
""",
        "inicio": """
def metricas_negocio(df):
    df = df.sort_values(["cliente", "fecha"])
    siguiente = ...
    repetido = ...
    return {
        "media": ...,
        "p90": ...,
        "repetidos": ...,
    }

m = metricas_negocio(df)
print(f"Resolución media: {m['media']:.1f} h · p90: {m['p90']:.1f} h · repetidos a 7 días: {m['repetidos']:.1%}")
""",
        "solucion": """
def metricas_negocio(df):
    df = df.sort_values(["cliente", "fecha"])
    siguiente = df.groupby("cliente")["fecha"].shift(-1)
    repetido = (siguiente - df["fecha"]) <= pd.Timedelta(days=7)
    return {
        "media": df["horas_resolucion"].mean(),
        "p90": df["horas_resolucion"].quantile(0.9),
        "repetidos": repetido.mean(),
    }

m = metricas_negocio(df)
print(f"Resolución media: {m['media']:.1f} h · p90: {m['p90']:.1f} h · repetidos a 7 días: {m['repetidos']:.1%}")
""",
        "comprobacion": """
prueba = pd.DataFrame({
    "cliente": [3, 1, 2, 1, 3],
    "fecha": pd.to_datetime(["2026-03-20", "2026-03-05", "2026-03-02", "2026-03-01", "2026-03-01"]),
    "horas_resolucion": [50, 20, 30, 10, 40],
})
mp = metricas_negocio(prueba)
assert mp["media"] == 30
assert abs(mp["p90"] - 46) < 1e-9
assert abs(mp["repetidos"] - 0.2) < 1e-9, "solo el primer reclamo del cliente 1 se repite dentro de 7 días"
assert m["p90"] > m["media"], "con cola larga, el p90 queda bastante arriba de la media"
""",
    }),
    ("md", """
**Para pensar:** la línea base de la diapositiva dice que hoy un reclamo crítico espera 11 horas. ¿Qué número esconde la media que sí muestra el p90?

## Métricas técnicas

Mil reclamos, de los que cerca del 5% son críticos. Comparamos dos clasificadores: la **línea base trivial**, que nunca predice crítico, y una **regla simple**, que detecta el 80% de los críticos y marca por error el 8% de los demás.
"""),
    ("code", """
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix

rng = np.random.default_rng(0)
n = 1000
y = (rng.random(n) < 0.05).astype(int)                 # 1 = crítico
base = np.zeros(n, dtype=int)
regla = np.where(y == 1, rng.random(n) < 0.80, rng.random(n) < 0.08).astype(int)
print("Críticos:", y.sum(), "de", n)
"""),
    ("ejercicio", {
        "consigna": "Escribí `evaluar(y, pred)`, que devuelve un diccionario con `accuracy`, `recall` y `precision`, usando las funciones de `sklearn.metrics` con `zero_division=0`. Después imprimí la tabla para la línea base y la regla.",
        "inicio": """
def evaluar(y, pred):
    ...

tabla = pd.DataFrame({"Base": evaluar(y, base), "Regla": evaluar(y, regla)}).T.round(3)
tabla
""",
        "solucion": """
def evaluar(y, pred):
    return {
        "accuracy": accuracy_score(y, pred),
        "recall": recall_score(y, pred, zero_division=0),
        "precision": precision_score(y, pred, zero_division=0),
    }

tabla = pd.DataFrame({"Base": evaluar(y, base), "Regla": evaluar(y, regla)}).T.round(3)
tabla
""",
        "comprobacion": """
eb, er = evaluar(y, base), evaluar(y, regla)
assert abs(eb["accuracy"] - (y == 0).mean()) < 1e-9 and eb["recall"] == 0 and eb["precision"] == 0
assert eb["accuracy"] > er["accuracy"], "la base gana en accuracy..."
assert er["recall"] > 0.7, "...pero la regla detecta la mayoría de los críticos"
assert er["precision"] < 0.5
""",
    }),
    ("ejercicio", {
        "consigna": """
La accuracy cuenta igual los dos errores, pero en Conecta no cuestan lo mismo:

- un **falso negativo** (un crítico que no detectamos) deja a muchos clientes sin servicio durante horas: supongamos que cuesta 50 unidades;
- un **falso positivo** (un normal marcado como crítico) le cuesta a un supervisor unos minutos de revisión: 2 unidades.

Escribí `costo(y, pred, c_fn=50, c_fp=2)` con `confusion_matrix(y, pred, labels=[0, 1]).ravel()`, que devuelve `tn, fp, fn, tp`. ¿Cuál de los dos clasificadores es más barato? ¿Con qué relación entre `c_fn` y `c_fp` la base sería mejor?
""",
        "inicio": """
def costo(y, pred, c_fn=50, c_fp=2):
    tn, fp, fn, tp = ...
    return ...

print("Costo base: ", costo(y, base))
print("Costo regla:", costo(y, regla))
""",
        "solucion": """
def costo(y, pred, c_fn=50, c_fp=2):
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return c_fn * fn + c_fp * fp

print("Costo base: ", costo(y, base))
print("Costo regla:", costo(y, regla))
# La base sería mejor solo si un falso negativo costara poco más que un falso positivo:
# por ejemplo, costo(y, regla, c_fn=3, c_fp=2) > costo(y, base, c_fn=3, c_fp=2).
""",
        "comprobacion": """
assert costo(np.array([1, 1, 0, 0]), np.array([1, 0, 1, 0])) == 52
assert costo(np.array([1, 0]), np.array([1, 0])) == 0
assert costo(y, regla) < costo(y, base), "con estos costos, la regla es mucho más barata"
""",
    }),
    ("md", """
## Requisitos no funcionales

Un requisito no funcional útil tiene un número y una forma de medirlo. El de latencia de Conecta dice: **responder en menos de 300 ms en el 95% de los casos**. Medimos dos servicios candidatos, con tiempos simulados.
"""),
    ("code", """
rng = np.random.default_rng(5)
latencias = {
    "modelo_chico": rng.lognormal(mean=np.log(80), sigma=0.5, size=2000),     # en milisegundos
    "modelo_grande": rng.lognormal(mean=np.log(150), sigma=0.6, size=2000),
}
COSTO_HORA_USD = {"modelo_chico": 0.40, "modelo_grande": 3.20}   # costo del servidor
RECLAMOS_POR_HORA = 8000 / 24
for nombre, lat in latencias.items():
    print(f"{nombre:14s} media={lat.mean():6.1f} ms")
"""),
    ("ejercicio", {
        "consigna": """
Escribí `cumple_latencia(latencias, limite=300, percentil=95)`, que devuelve `True` si el percentil pedido es menor que el límite (usá `np.percentile`). Escribí también `costo_por_reclamo(nombre)` con los datos de la celda anterior. Después armá un diccionario `resumen` con, para cada servicio, la media, el p95, si cumple la latencia y si cumple el costo (menos de USD 0,01 por reclamo).
""",
        "inicio": """
def cumple_latencia(latencias, limite=300, percentil=95):
    ...

def costo_por_reclamo(nombre):
    ...

resumen = {}
for nombre, lat in latencias.items():
    resumen[nombre] = {
        "media_ms": ...,
        "p95_ms": ...,
        "cumple_latencia": ...,
        "cumple_costo": ...,
    }
pd.DataFrame(resumen).T
""",
        "solucion": """
def cumple_latencia(latencias, limite=300, percentil=95):
    return bool(np.percentile(latencias, percentil) < limite)

def costo_por_reclamo(nombre):
    return COSTO_HORA_USD[nombre] / RECLAMOS_POR_HORA

resumen = {}
for nombre, lat in latencias.items():
    resumen[nombre] = {
        "media_ms": round(lat.mean(), 1),
        "p95_ms": round(np.percentile(lat, 95), 1),
        "cumple_latencia": cumple_latencia(lat),
        "cumple_costo": costo_por_reclamo(nombre) < 0.01,
    }
pd.DataFrame(resumen).T
""",
        "comprobacion": """
tramposo = np.array([100] * 90 + [1000] * 10)       # media de 190 ms, pero el 10% tarda 1 segundo
assert tramposo.mean() < 300 and not cumple_latencia(tramposo), "la media cumple; el p95 no"
assert cumple_latencia(np.full(100, 120))
assert resumen["modelo_chico"]["cumple_latencia"] and not resumen["modelo_grande"]["cumple_latencia"]
assert resumen["modelo_chico"]["cumple_costo"]
""",
    }),
    ("md", """
## Sesgo: medir por grupo

En la clase vimos que un buen promedio puede esconder un grupo mal atendido. Agregamos la zona de cada reclamo y simulamos una regla que detecta peor los cortes de la zona rural, donde los clientes reclaman menos por la app.
"""),
    ("code", """
rng = np.random.default_rng(3)
n_z = 5000                                             # más reclamos, para tener críticos en todas las zonas
y_z = (rng.random(n_z) < 0.05).astype(int)
zona = rng.choice(["Centro", "Norte", "Rural"], size=n_z, p=[0.6, 0.3, 0.1])
p_deteccion = np.where(zona == "Rural", 0.45, 0.85)
regla_zona = np.where(y_z == 1, rng.random(n_z) < p_deteccion, rng.random(n_z) < 0.08).astype(int)
print("Críticos por zona:", pd.Series(zona[y_z == 1]).value_counts().to_dict())
print("Recall global:", round(recall_score(y_z, regla_zona), 2))
"""),
    ("ejercicio", {
        "consigna": "Escribí `recall_por_zona(y, pred, zona)`, que devuelve una `pd.Series` con el recall de cada zona (índice: nombre de la zona, ordenado). Pista: armá un `DataFrame`, quedate con los críticos y agrupá. ¿Qué zona queda más lejos del recall global?",
        "inicio": """
def recall_por_zona(y, pred, zona):
    ...

rz = recall_por_zona(y_z, regla_zona, zona)
rz.round(2)
""",
        "solucion": """
def recall_por_zona(y, pred, zona):
    d = pd.DataFrame({"y": y, "pred": pred, "zona": zona})
    return d[d.y == 1].groupby("zona")["pred"].mean().sort_index()

rz = recall_por_zona(y_z, regla_zona, zona)
rz.round(2)
""",
        "comprobacion": """
chico = recall_por_zona(np.array([1, 1, 1, 0, 1]), np.array([1, 0, 1, 1, 0]), np.array(["A", "A", "B", "B", "B"]))
assert list(chico.index) == ["A", "B"] and list(chico.values) == [0.5, 0.5]
assert list(rz.index) == ["Centro", "Norte", "Rural"]
assert rz.idxmin() == "Rural" and rz["Rural"] < recall_score(y_z, regla_zona)
""",
    }),
    ("md", """
## Para entregar (Entrega 1)

Subí el repositorio de tu grupo a GitHub o GitLab con la estructura de la primera parte y compartilo con el docente. La Entrega 1 vence el día anterior a la clase de la semana 3.

Repetí este laboratorio con el dominio de tu grupo y llevá los resultados al informe:

1. La descripción PEAS de tu dominio, como la de Conecta en la primera parte.
2. La definición del problema en cinco respuestas, con un criterio de éxito medible.
3. Dos métricas de negocio y dos técnicas, cada una con su **definición escrita** (no solo el código) y su línea base.
4. Al menos un requisito no funcional con número y forma de medirlo.
5. Qué grupo podría quedar peor atendido por tu sistema y cómo lo medirías.

**Para pensar:** en el ejercicio 4, ¿quién decide cuánto cuesta un falso negativo? ¿Es una decisión técnica?
"""),
]
