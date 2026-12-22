TITULO = "Sistemas adaptativos, aprendizaje online y deriva de concepto"

DEMO = [
    ("md", """
## 1. Cuatro formas de cambiar

Conecta tiene una regla vieja para marcar reclamos urgentes: **urgente si el cliente reclamó 3 veces o más** (concepto A). Con la tormenta, lo que importa pasa a ser otra cosa: **urgente si es rural** (concepto B).

Simulamos el paso de A a B de las cuatro formas que vimos en la teoría y medimos la exactitud móvil de la regla vieja, que nunca se actualiza. Mirá la forma de cada curva, no el valor.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

N = 8000
t = np.arange(N)

def peso_de_b(tipo):
    \"\"\"Cuánto pesa el concepto B en cada instante (0 = solo A, 1 = solo B).\"\"\"
    if tipo == "Abrupta":
        return (t >= 4000).astype(float)
    if tipo == "Gradual":         # A y B se alternan; B aparece cada vez más seguido
        return np.clip((t - 2500) / 3000, 0, 1)
    if tipo == "Incremental":     # pasa por conceptos intermedios
        return np.clip((t - 2500) / 3000, 0, 1)
    if tipo == "Recurrente":      # la tormenta va y viene
        return ((t // 2000) % 2 == 1).astype(float)

def simular(tipo, semilla=0):
    rng = np.random.default_rng(semilla)
    previos = rng.integers(0, 6, N)
    rural = rng.random(N) < 0.3
    p_a = np.where(previos >= 3, 0.9, 0.1)
    p_b = np.where(rural, 0.9, 0.1)
    w = peso_de_b(tipo)
    if tipo == "Incremental":
        p = (1 - w) * p_a + w * p_b                       # un concepto mezclado
    else:
        p = np.where(rng.random(N) < w, p_b, p_a)         # o es A o es B
    y = rng.random(N) < p
    acierto = (previos >= 3) == y                          # la regla vieja
    return np.convolve(acierto, np.ones(300) / 300, mode="valid")

fig, ejes = plt.subplots(1, 4, figsize=(13, 3), sharey=True)
for eje, tipo in zip(ejes, ["Abrupta", "Gradual", "Incremental", "Recurrente"]):
    eje.plot(simular(tipo))
    eje.set_title(tipo); eje.set_xlabel("Reclamos")
ejes[0].set_ylabel("Exactitud móvil (300)")
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- La abrupta y la recurrente se ven como escalones: un detector las encuentra rápido.
- La gradual y la incremental dan curvas casi iguales vistas desde la exactitud, aunque el mecanismo es distinto. ¿Qué haría falta mirar para distinguirlas?
- En la recurrente, ¿conviene tirar el modelo viejo cuando llega la tormenta? Cuando pase, lo vamos a volver a necesitar.
"""),
    ("md", """
## 2. La tasa de aprendizaje: reaccionar u oscilar

Ahora el modelo sí aprende de a un reclamo por vez: una regresión logística online de `river`, con gradiente online. Cambiamos solo η, la tasa de aprendizaje. La tormenta llega en el reclamo 5.000.

Preguntá antes de correr: **¿qué η va a recuperarse más rápido después de la tormenta? ¿Y cuál va a andar mejor antes?**
"""),
    ("code", """
import random
from river import linear_model, optim, preprocessing, metrics, utils

def reclamos(n=10_000, cambio=5_000, seed=42):
    rng = random.Random(seed)
    for t in range(n):
        x = {"previos": rng.randint(0, 5), "rural": int(rng.random() < 0.3),
             "fibra": int(rng.random() < 0.4), "antig": rng.randint(1, 120)}
        if t < cambio:
            p = 0.9 if x["previos"] >= 3 else 0.1
        else:
            p = 0.9 if x["rural"] else 0.1
        yield x, int(rng.random() < p)

def curva(eta):
    modelo = preprocessing.StandardScaler() | linear_model.LogisticRegression(optimizer=optim.SGD(eta))
    acc = utils.Rolling(metrics.Accuracy, window_size=200)
    puntos = []
    for t, (x, y) in enumerate(reclamos()):
        acc.update(y, modelo.predict_one(x))      # prequential: primero medir
        modelo.learn_one(x, y)                    # después aprender
        if t % 100 == 99:
            puntos.append(acc.get())
    return puntos

plt.figure(figsize=(9, 3.5))
for eta in [0.002, 0.05, 1.0]:
    plt.plot(np.arange(1, 101) * 100, curva(eta), label=f"η = {eta}")
plt.axvline(5000, color="gray", linestyle="--")
plt.xlabel("Reclamos"); plt.ylabel("Exactitud móvil (200)"); plt.ylim(0.4, 1)
plt.legend(); plt.title("Mismo modelo, distinta tasa de aprendizaje"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:** con η = 0,002 el modelo es estable pero tarda más de mil reclamos en enterarse de la tormenta. Con η = 1 se entera enseguida, pero antes de la tormenta oscila y pierde exactitud: persigue el ruido de cada reclamo. η = 0,05 es un buen punto medio para este flujo, pero no hay un valor que sirva siempre. Es el mismo compromiso que el largo de una ventana deslizante: corta reacciona rápido pero es ruidosa, larga es estable pero tarda.
"""),
    ("md", """
## 3. Tres detectores, la misma señal

Los detectores vigilan una señal, como el error del modelo (1 si se equivocó, 0 si acertó). Simulamos 20 flujos de 4.000 errores: la tasa de error pasa de 10 % a 30 % en el instante 2.000. Contamos dos cosas: las **falsas alarmas** (avisos antes del cambio) y el **retraso** (cuánto tarda el primer aviso después del cambio).
"""),
    ("code", """
from river import drift

detectores = {"DDM": drift.binary.DDM, "ADWIN": drift.ADWIN, "Page-Hinkley": drift.PageHinkley}
resultados = {}
for nombre, Detector in detectores.items():
    falsas, retrasos = 0, []
    for semilla in range(20):
        rng = np.random.default_rng(semilla)
        error = rng.random(4000) < np.where(np.arange(4000) < 2000, 0.1, 0.3)
        detector, primero = Detector(), None
        for t, e in enumerate(error):
            detector.update(int(e))
            if detector.drift_detected:
                if t < 2000:
                    falsas += 1
                elif primero is None:
                    primero = t - 2000
        retrasos.append(primero)
    resultados[nombre] = (falsas, retrasos)
    print(f"{nombre:13s} falsas alarmas: {falsas:3d}   retraso mediano: {np.median(retrasos):5.0f} errores")

plt.figure(figsize=(7, 3))
plt.boxplot([r for _, r in resultados.values()], tick_labels=list(resultados), orientation="horizontal")
plt.xlabel("Retraso hasta el primer aviso (errores)"); plt.title("¿Cuánto tarda cada detector?")
plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- DDM avisa tan rápido como ADWIN, pero da falsas alarmas: al principio tiene pocos datos y su estimación de p y s es mala.
- ADWIN no dio ninguna falsa alarma y avisa en unos 100 errores: por eso lo usamos en el laboratorio.
- Page-Hinkley es el más lento con su umbral λ por defecto. Bajar λ lo hace más rápido... y más nervioso.
- En producción, ¿qué cuesta más en Conecta: una falsa alarma (reentrenar de más) o una deriva detectada tarde (cientos de reclamos mal priorizados)?
"""),
]

GUIA = [
    ("md", """
En este laboratorio simulamos el flujo de reclamos de Conecta con una tormenta en el reclamo 5.000. Entrenamos modelos que aprenden de a un reclamo o de a lotes chicos, vigilamos su error con ADWIN y comparamos un modelo que reacciona a la deriva con uno que no.

Si `river` no está instalado, instalalo en tu entorno virtual con `pip install river`. Corré primero esta celda: define el flujo de reclamos, igual a `flujo.py` de las diapositivas.
"""),
    ("code", """
import random
import numpy as np
import matplotlib.pyplot as plt
from river import drift, metrics, tree, utils

def reclamos(n=10_000, cambio=5_000, seed=42):
    \"\"\"Flujo de reclamos de Conecta; en t = cambio llega la tormenta.\"\"\"
    rng = random.Random(seed)
    for t in range(n):
        x = {"previos": rng.randint(0, 5),
             "rural": int(rng.random() < 0.3),
             "fibra": int(rng.random() < 0.4),
             "antig": rng.randint(1, 120)}
        if t < cambio:   # antes: urgente si reclamó muchas veces
            p = 0.9 if x["previos"] >= 3 else 0.1
        else:            # después: urgente si es rural
            p = 0.9 if x["rural"] else 0.1
        yield x, int(rng.random() < p)

for x, y in list(reclamos())[:3]:
    print(x, "->", y)
"""),
    ("ejercicio", {
        "consigna": """
Un árbol de Hoeffding divide una hoja cuando la mejor variable supera a la segunda en más de

$$\\varepsilon = \\sqrt{\\frac{R^2 \\ln(1/\\delta)}{2n}}$$

Escribí la función `epsilon(n, R=1, delta=1e-7)` y calculá ε para 200, 1.000 y 5.000 reclamos en la hoja. Compará con la diapositiva: ¿qué pasa con ε cuando la hoja ve más datos?
""",
        "inicio": """
import math

def epsilon(n, R=1, delta=1e-7):
    ...

for n in (200, 1000, 5000):
    print(n, round(epsilon(n), 2))
""",
        "solucion": """
import math

def epsilon(n, R=1, delta=1e-7):
    return math.sqrt(R ** 2 * math.log(1 / delta) / (2 * n))

for n in (200, 1000, 5000):
    print(n, round(epsilon(n), 2))
# Con más datos, ε baja: el árbol puede decidir entre variables cada vez más parecidas.
""",
        "comprobacion": """
assert [round(epsilon(n), 2) for n in (200, 1000, 5000)] == [0.20, 0.09, 0.04]
assert epsilon(1000, delta=1e-3) < epsilon(1000), "con δ más grande, la exigencia es menor"
""",
    }),
    ("ejercicio", {
        "consigna": """
Primero, aprendizaje **incremental** con scikit-learn. Pasá el flujo a matrices con `a_matriz` y recorrelo en lotes de 500. Para cada lote, salvo el primero, medí la exactitud del modelo **antes** de entrenarlo con ese lote (`score`) y guardala en `exactitudes`; después llamá a `partial_fit`. Acordate: en la primera llamada hay que pasar `classes=[0, 1]`.
""",
        "inicio": """
from sklearn.linear_model import SGDClassifier

def a_matriz(flujo):
    datos = list(flujo)
    X = np.array([[x["previos"], x["rural"], x["fibra"], x["antig"] / 120] for x, _ in datos])
    y = np.array([y for _, y in datos])
    return X, y

X, y = a_matriz(reclamos())
sgd = SGDClassifier(loss="log_loss", learning_rate="constant", eta0=0.05, random_state=0)
exactitudes = []
for inicio in range(0, len(y), 500):
    X_lote, y_lote = X[inicio:inicio + 500], y[inicio:inicio + 500]
    ...

print([round(e, 2) for e in exactitudes])
""",
        "solucion": """
from sklearn.linear_model import SGDClassifier

def a_matriz(flujo):
    datos = list(flujo)
    X = np.array([[x["previos"], x["rural"], x["fibra"], x["antig"] / 120] for x, _ in datos])
    y = np.array([y for _, y in datos])
    return X, y

X, y = a_matriz(reclamos())
sgd = SGDClassifier(loss="log_loss", learning_rate="constant", eta0=0.05, random_state=0)
exactitudes = []
for inicio in range(0, len(y), 500):
    X_lote, y_lote = X[inicio:inicio + 500], y[inicio:inicio + 500]
    if inicio > 0:
        exactitudes.append(sgd.score(X_lote, y_lote))   # primero medir
    sgd.partial_fit(X_lote, y_lote, classes=[0, 1])      # después aprender

print([round(e, 2) for e in exactitudes])
""",
        "comprobacion": """
assert len(exactitudes) == 19, "un valor por lote, salvo el primero"
assert min(exactitudes[:9]) > 0.75, "antes de la tormenta el modelo anda bien"
assert exactitudes[9] < 0.6, "el lote 5.000-5.500 es el de la tormenta: tiene que caer"
assert exactitudes[10] > 0.85, "con lotes nuevos, el modelo incremental se recupera"
""",
    }),
    ("md", """
## Aprendizaje online con river

En `river` cada reclamo es un diccionario y el modelo aprende de a uno: `predict_one(x)` y `learn_one(x, y)`. En la evaluación **prequential**, cada reclamo primero evalúa al modelo y recién después lo entrena. Para la exactitud de los últimos 500 reclamos usamos `utils.Rolling(metrics.Accuracy, window_size=500)`: fijate que recibe la clase `metrics.Accuracy`, no una instancia.
"""),
    ("ejercicio", {
        "consigna": "Escribí `prequential_sin_reaccion()`: recorre el flujo con un `tree.HoeffdingTreeClassifier(grace_period=100)`, predice, actualiza la exactitud móvil (solo si la predicción no es `None`) y después aprende. Cada 500 reclamos guardá `acc.get()` en la lista `curva` y devolvela.",
        "inicio": """
def prequential_sin_reaccion():
    modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    acc = utils.Rolling(metrics.Accuracy, window_size=500)
    curva = []
    for t, (x, y) in enumerate(reclamos()):
        ...
    return curva

curva_fija = prequential_sin_reaccion()
print([round(a, 2) for a in curva_fija])
""",
        "solucion": """
def prequential_sin_reaccion():
    modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    acc = utils.Rolling(metrics.Accuracy, window_size=500)
    curva = []
    for t, (x, y) in enumerate(reclamos()):
        y_pred = modelo.predict_one(x)        # 1) predecir
        if y_pred is not None:
            acc.update(y, y_pred)
        modelo.learn_one(x, y)                # 2) recién ahí aprender
        if t % 500 == 499:
            curva.append(acc.get())
    return curva

curva_fija = prequential_sin_reaccion()
print([round(a, 2) for a in curva_fija])
""",
        "comprobacion": """
assert len(curva_fija) == 20
assert curva_fija[9] > 0.85, "antes de la tormenta la exactitud ronda 0,9"
assert curva_fija[10] < 0.6, "justo después de la tormenta, cae a la mitad"
assert curva_fija[15] < 0.7, "y tarda mucho en recuperarse solo"
""",
    }),
    ("ejercicio", {
        "consigna": "Antes de conectar ADWIN al modelo, probalo con una señal conocida. Escribí `primera_deriva(senal, delta=0.002)`: le pasa a un `drift.ADWIN(delta=delta)` cada valor de la señal y devuelve la posición del primer aviso (`drift_detected`), o `None` si no avisa nunca. Probalo con un error que pasa de 10 % a 40 % en la posición 1.000, y con uno que no cambia.",
        "inicio": """
def primera_deriva(senal, delta=0.002):
    detector = drift.ADWIN(delta=delta)
    ...

rng = np.random.default_rng(0)
con_cambio = (rng.random(3000) < np.where(np.arange(3000) < 1000, 0.1, 0.4)).astype(int)
sin_cambio = (rng.random(3000) < 0.1).astype(int)
print(primera_deriva(con_cambio), primera_deriva(sin_cambio))
""",
        "solucion": """
def primera_deriva(senal, delta=0.002):
    detector = drift.ADWIN(delta=delta)
    for t, valor in enumerate(senal):
        detector.update(int(valor))
        if detector.drift_detected:
            return t
    return None

rng = np.random.default_rng(0)
con_cambio = (rng.random(3000) < np.where(np.arange(3000) < 1000, 0.1, 0.4)).astype(int)
sin_cambio = (rng.random(3000) < 0.1).astype(int)
print(primera_deriva(con_cambio), primera_deriva(sin_cambio))
""",
        "comprobacion": """
t_aviso = primera_deriva(con_cambio)
assert t_aviso is not None and 1000 <= t_aviso < 1300, "ADWIN tiene que avisar poco después del cambio"
assert primera_deriva(sin_cambio) is None, "sin cambio no debería avisar"
""",
    }),
    ("ejercicio", {
        "consigna": "Ahora el laboratorio completo, como `deriva.py`: escribí `prequential_con_adwin()`, igual que el ejercicio 3 pero con un `drift.ADWIN(delta=0.002)` que vigila el error (`int(y_pred != y)`). Cuando ADWIN detecta deriva, guardá `t` en `detecciones` y reemplazá el modelo por un árbol nuevo. Devolvé `detecciones` y `curva`.",
        "inicio": """
def prequential_con_adwin():
    modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    detector = drift.ADWIN(delta=0.002)
    acc = utils.Rolling(metrics.Accuracy, window_size=500)
    detecciones, curva = [], []
    for t, (x, y) in enumerate(reclamos()):
        ...
    return detecciones, curva

detecciones, curva_adwin = prequential_con_adwin()
print("Deriva detectada en:", detecciones)
print([round(a, 2) for a in curva_adwin])
""",
        "solucion": """
def prequential_con_adwin():
    modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    detector = drift.ADWIN(delta=0.002)
    acc = utils.Rolling(metrics.Accuracy, window_size=500)
    detecciones, curva = [], []
    for t, (x, y) in enumerate(reclamos()):
        y_pred = modelo.predict_one(x)
        if y_pred is not None:
            acc.update(y, y_pred)
            detector.update(int(y_pred != y))      # error 0 o 1
            if detector.drift_detected:
                detecciones.append(t)
                modelo = tree.HoeffdingTreeClassifier(grace_period=100)
        modelo.learn_one(x, y)
        if t % 500 == 499:
            curva.append(acc.get())
    return detecciones, curva

detecciones, curva_adwin = prequential_con_adwin()
print("Deriva detectada en:", detecciones)
print([round(a, 2) for a in curva_adwin])
""",
        "comprobacion": """
assert any(5000 <= t < 5300 for t in detecciones), "ADWIN tiene que avisar poco después del reclamo 5.000"
assert not any(t < 5000 for t in detecciones), "antes de la tormenta no hay deriva"
assert curva_adwin[11] > 0.85, "con el reinicio, a los 1.000 reclamos ya se recuperó"
""",
    }),
    ("ejercicio", {
        "consigna": "Graficá las dos curvas (sin reacción y con ADWIN) en el mismo gráfico, con una línea vertical en el reclamo 5.000. Calculá la exactitud media de cada una después de la tormenta (de la posición 10 en adelante de cada curva) y guardala en `media_fija` y `media_adwin`. ¿Cuántos reclamos mal priorizados se evitaron, más o menos?",
        "inicio": """
eje_x = np.arange(1, 21) * 500
plt.figure(figsize=(9, 3.5))
...
plt.show()

media_fija = ...
media_adwin = ...
print(f"Sin reacción: {media_fija:.2f}   Con ADWIN: {media_adwin:.2f}")
""",
        "solucion": """
eje_x = np.arange(1, 21) * 500
plt.figure(figsize=(9, 3.5))
plt.plot(eje_x, curva_fija, marker="o", label="Sin reacción")
plt.plot(eje_x, curva_adwin, marker="o", label="Reinicio con ADWIN")
plt.axvline(5000, color="gray", linestyle="--", label="Tormenta")
plt.xlabel("Reclamos procesados"); plt.ylabel("Exactitud en los últimos 500")
plt.ylim(0.4, 1); plt.legend(); plt.tight_layout()
plt.show()

media_fija = np.mean(curva_fija[10:])
media_adwin = np.mean(curva_adwin[10:])
print(f"Sin reacción: {media_fija:.2f}   Con ADWIN: {media_adwin:.2f}")
print(f"Reclamos mal priorizados evitados: unos {(media_adwin - media_fija) * 5000:.0f}")
""",
        "comprobacion": """
assert media_adwin - media_fija > 0.2, "reaccionar a la deriva tiene que mejorar mucho la exactitud"
""",
    }),
    ("md", """
## Para pensar

- Reiniciar el árbol tira todo lo aprendido. Si la tormenta es una **deriva recurrente**, ¿qué harías con el modelo anterior en lugar de descartarlo?
- Un cliente que escribe "sin servicio" en todos sus reclamos para ganar prioridad, ¿cómo afecta a un modelo que aprende online? ¿Qué control agregarías?
"""),
]
