TITULO = "Decisión secuencial, humano en el circuito y explicabilidad"

DEMO = [
    ("md", """
## 1. El reclamo como MDP: ¿diagnosticar primero o mandar al técnico?

Es el MDP de la diapositiva. Desde **Abierto** hay dos acciones: diagnosticar en forma remota o enviar un técnico.

- El diagnóstico cuesta 1 y resuelve con probabilidad 0,6; si falla, pasa a visita.
- La visita cuesta 3 y resuelve con 0,9; con 0,1 el cliente se da de baja (−50).
- Resolver vale +10. Descuento γ = 0,9.

Escribimos las transiciones como listas de `(probabilidad, estado siguiente, recompensa)` y aplicamos la ecuación de Bellman hasta que los valores no cambian: **iteración de valores**.
"""),
    ("code", """
import numpy as np
import matplotlib.pyplot as plt

def armar_mdp(p_diag=0.6):
    return {
        "Abierto": {"diagnosticar": [(1.0, "Diagnóstico", 0)],
                    "enviar técnico": [(1.0, "Visita", 0)]},
        "Diagnóstico": {"ejecutar": [(p_diag, "Resuelto", -1 + 10), (1 - p_diag, "Visita", -1)]},
        "Visita": {"ejecutar": [(0.9, "Resuelto", -3 + 10), (0.1, "Baja", -3 - 50)]},
        "Resuelto": {}, "Baja": {},                     # estados finales
    }

def iterar_valores(P, gamma=0.9, iteraciones=50):
    V = {s: 0.0 for s in P}
    for _ in range(iteraciones):
        Q = {s: {a: sum(prob * (r + gamma * V[s2]) for prob, s2, r in trans)
                 for a, trans in acciones.items()} for s, acciones in P.items()}
        V = {s: max(Q[s].values()) if Q[s] else 0.0 for s in P}
    return V, Q

V, Q = iterar_valores(armar_mdp())
for s in ["Visita", "Diagnóstico", "Abierto"]:
    print(f"{s:12s}", {a: round(q, 2) for a, q in Q[s].items()})
"""),
    ("md", """
**Para comentar:** son los números de la diapositiva. Diagnosticar primero vale 4,82 y enviar el técnico, 0,9. La política óptima es *diagnosticar*, aunque el diagnóstico pueda fallar.

**Pregunta al curso:** si el diagnóstico remoto funcionara peor, ¿a partir de qué probabilidad de éxito conviene mandar al técnico directamente? Que apuesten un número antes de correr la celda.
"""),
    ("code", """
ps = np.linspace(0, 1, 101)
q_diag, q_tec = [], []
for p_d in ps:
    _, Q = iterar_valores(armar_mdp(p_d))
    q_diag.append(Q["Abierto"]["diagnosticar"]); q_tec.append(Q["Abierto"]["enviar técnico"])
q_diag, q_tec = np.array(q_diag), np.array(q_tec)
corte = ps[np.argmax(q_diag > q_tec)]
print(f"Conviene diagnosticar primero si el diagnóstico resuelve más del {corte:.0%} de las veces")

plt.figure(figsize=(7, 3.2))
plt.plot(ps, q_diag, label="Q(Abierto, diagnosticar)", color="#0f6fc6")
plt.plot(ps, q_tec, label="Q(Abierto, enviar técnico)", color="black")
plt.axvline(corte, color="gray", linestyle=":")
plt.xlabel("Probabilidad de que el diagnóstico remoto resuelva"); plt.ylabel("Valor")
plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar:** el diagnóstico conviene aunque resuelva muy pocas veces, porque es barato y porque enviar al técnico tiene un riesgo de baja que pesa mucho. La política sale de mirar **todo lo que puede pasar después**, no solo el costo inmediato. Acá conocemos P; cuando no la conocemos, aparece Q-learning, que vemos en el laboratorio.
"""),
    ("md", """
## 2. Bandits: ¿por qué canal avisamos de un corte?

Conecta puede avisar por SMS, llamada o la app. No sabe cuál responde mejor: solo ve si el cliente respondió por el canal que usó. Las tasas reales (que el agente no conoce) son 0,20, 0,35 y 0,30.

Comparamos tres estrategias durante 3.000 avisos, repitiendo 30 veces. Medimos el **arrepentimiento**: cuántas respuestas perdimos por no usar siempre el mejor canal.
"""),
    ("code", """
CANALES = ["SMS", "llamada", "app"]
TASAS = np.array([0.20, 0.35, 0.30])

def correr(estrategia, n=3000, semilla=0, eps=0.1, c=0.5):
    rng = np.random.default_rng(semilla)
    veces, exitos = np.zeros(3), np.zeros(3)
    perdido = np.zeros(n)
    for t in range(n):
        if t < 3:
            a = t                                            # prueba cada canal una vez
        elif estrategia == "ε-greedy" and rng.random() < eps:
            a = int(rng.integers(3))                         # explora al azar
        elif estrategia == "UCB":
            a = int(np.argmax(exitos / veces + c * np.sqrt(np.log(t) / veces)))
        else:
            a = int(np.argmax(exitos / veces))               # explota la mejor estimada
        respondio = rng.random() < TASAS[a]
        veces[a] += 1; exitos[a] += respondio
        perdido[t] = TASAS.max() - TASAS[a]
    return perdido.cumsum(), veces

plt.figure(figsize=(7, 3.5))
for estrategia, color in [("Siempre explotar", "#c60"), ("ε-greedy", "#48a"), ("UCB", "#0f6fc6")]:
    corridas = [correr(estrategia, semilla=s) for s in range(30)]
    curva = np.mean([c for c, _ in corridas], axis=0)
    uso = np.mean([v for _, v in corridas], axis=0) / 3000
    plt.plot(curva, label=estrategia, color=color)
    print(f"{estrategia:17s} arrepentimiento {curva[-1]:5.0f} | uso: " +
          ", ".join(f"{c} {u:.0%}" for c, u in zip(CANALES, uso)))
plt.xlabel("Avisos enviados"); plt.ylabel("Respuestas perdidas (acumulado)")
plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para preguntar al curso:**

- ¿Por qué *siempre explotar* pierde tanto? Si al principio la llamada tuvo mala suerte, nunca la vuelve a probar.
- ε-greedy sigue explorando un 10 % para siempre, incluso el SMS, que ya sabemos que es malo: su curva sigue subiendo en línea recta.
- UCB explora lo que probó poco y deja de explorar lo que ya sabe que es malo.
- En un bandit **contextual**, el canal se elige según el cliente: a los jóvenes quizá les conviene la app.
"""),
    ("md", """
## 3. ¿Cuántos operadores necesita la zona gris?

El sistema decide solo en los extremos y una persona revisa la zona gris, entre 0,10 y 0,35. El ancho de esa zona no es una decisión técnica: se dimensiona con la capacidad del equipo. Simulamos las probabilidades de un día de 3.000 reclamos y probamos tres anchos.
"""),
    ("code", """
rng = np.random.default_rng(0)
p_dia = 1 / (1 + np.exp(-rng.normal(-3.5, 1.5, 3000)))   # p(urgente) de un día
MINUTOS_POR_CASO, HORAS_POR_TURNO = 8, 8

for bajo, alto in [(0.15, 0.25), (0.10, 0.35), (0.05, 0.50)]:
    casos = int(np.sum((p_dia >= bajo) & (p_dia < alto)))
    horas = casos * MINUTOS_POR_CASO / 60
    print(f"zona {bajo:.2f} a {alto:.2f}: {casos:4d} casos ({casos / 3000:.0%}), "
          f"{horas:5.1f} h, {horas / HORAS_POR_TURNO:4.1f} operadores")

plt.figure(figsize=(7, 3))
plt.hist(p_dia, bins=60, range=(0, 0.8), color="#48a")
plt.axvspan(0.10, 0.35, color="orange", alpha=0.25, label="Revisión humana")
plt.axvline(0.20, color="black", linestyle="--", label="Umbral por costos")
plt.xlabel("p(urgente)"); plt.ylabel("Reclamos"); plt.legend(); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar:** cuanto más ancha la zona gris, menos errores automáticos y más operadores. ¿Cuántos operadores tiene Conecta? Esa respuesta fija el ancho. Y no se olviden de las otras dos fuentes de supervisión: las reglas de escalamiento (monto alto, tercer reclamo del mes) y la muestra aleatoria del 2 % de las decisiones automáticas.
"""),
]

GUIA = [
    ("md", """
En este laboratorio hacemos dos cosas:

1. Entrenamos un agente con **Q-learning** en FrozenLake, una grilla de 4 × 4: el agente sale de la esquina superior izquierda y tiene que llegar a la meta (abajo a la derecha) sin caer en los agujeros. Usamos la versión sin resbalar, con transiciones deterministas.
2. Explicamos con **SHAP** un modelo de prioridad de Conecta y armamos el registro de cada decisión, que pide la Entrega 4.

Si el tiempo no alcanza, hacé primero la parte de SHAP y dejá FrozenLake de tarea.
"""),
    ("ejercicio", {
        "consigna": """
Escribí `actualizar_q`, que aplica la regla de Q-learning y devuelve el nuevo valor:

Q(s, a) ← Q(s, a) + α · [r + γ · max Q(s', ·) − Q(s, a)]

Si el episodio terminó (`terminal=True`), no hay futuro: el objetivo es solo r. Comprobá con el ejemplo de la diapositiva: Q = 0,40; r = 0; γ = 0,9; max Q(s') = 0,60; α = 0,1 da 0,414.
""",
        "inicio": """
def actualizar_q(q, r, max_q_siguiente, alfa, gamma, terminal=False):
    objetivo = ...
    return ...

print(actualizar_q(0.40, 0, 0.60, alfa=0.1, gamma=0.9))
""",
        "solucion": """
def actualizar_q(q, r, max_q_siguiente, alfa, gamma, terminal=False):
    objetivo = r + gamma * max_q_siguiente * (not terminal)
    return q + alfa * (objetivo - q)

print(actualizar_q(0.40, 0, 0.60, alfa=0.1, gamma=0.9))
""",
        "comprobacion": """
assert abs(actualizar_q(0.40, 0, 0.60, alfa=0.1, gamma=0.9) - 0.414) < 1e-9
assert abs(actualizar_q(0.5, 1, 0.5, alfa=0.1, gamma=0.9) - 0.595) < 1e-9, "pregunta 1 de la clase"
assert abs(actualizar_q(0.5, 1, 0.5, alfa=0.1, gamma=0.9, terminal=True) - 0.55) < 1e-9, "en un estado final no hay futuro"
""",
    }),
    ("ejercicio", {
        "consigna": "Escribí `elegir_accion` con la estrategia **ε-greedy**: con probabilidad ε elige una acción al azar (`rng.integers`); si no, elige la de mayor Q en ese estado y, si hay empate, elige al azar entre las empatadas (`rng.choice`). Sin el desempate al azar, con la tabla Q en cero el agente siempre elegiría la acción 0.",
        "inicio": """
import numpy as np

def elegir_accion(Q, s, eps, rng):
    if rng.random() < eps:                      # explorar
        return ...
    mejores = ...                               # índices de las acciones con Q máximo
    return ...                                  # explotar
""",
        "solucion": """
import numpy as np

def elegir_accion(Q, s, eps, rng):
    if rng.random() < eps:                      # explorar
        return int(rng.integers(Q.shape[1]))
    mejores = np.flatnonzero(Q[s] == Q[s].max())   # índices de las acciones con Q máximo
    return int(rng.choice(mejores))             # explotar
""",
        "comprobacion": """
_rng = np.random.default_rng(0)
_Q = np.array([[0, 1, 1, 0], [0, 0, 0, 0]], dtype=float)
elegidas = {elegir_accion(_Q, 0, 0.0, _rng) for _ in range(200)}
assert elegidas == {1, 2}, "con ε = 0 elige solo entre las mejores, y desempata al azar"
assert {elegir_accion(_Q, 1, 0.0, _rng) for _ in range(200)} == {0, 1, 2, 3}, "con todo en cero, cualquiera"
assert {elegir_accion(_Q, 0, 1.0, _rng) for _ in range(200)} == {0, 1, 2, 3}, "con ε = 1 explora todas"
""",
    }),
    ("ejercicio", {
        "consigna": "Completá el bucle de entrenamiento con tus dos funciones: 3.000 episodios, α = 0,1, γ = 0,95 y ε = 0,2. `env.step` devuelve `(s2, r, term, trunc, info)`; el episodio termina con `term` (meta o agujero) o `trunc` (límite de pasos).",
        "inicio": """
import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=False)
Q = np.zeros((env.observation_space.n, env.action_space.n))   # 16 estados x 4 acciones
alfa, gamma, eps = 0.1, 0.95, 0.2
rng = np.random.default_rng(0)

for episodio in range(3000):
    s, _ = env.reset(seed=episodio)
    fin = False
    while not fin:
        a = ...
        s2, r, term, trunc, _ = env.step(a)
        Q[s, a] = ...
        s, fin = ...

print(np.argmax(Q, axis=1).reshape(4, 4))  # 0:izq 1:abajo 2:der 3:arriba
""",
        "solucion": """
import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=False)
Q = np.zeros((env.observation_space.n, env.action_space.n))   # 16 estados x 4 acciones
alfa, gamma, eps = 0.1, 0.95, 0.2
rng = np.random.default_rng(0)

for episodio in range(3000):
    s, _ = env.reset(seed=episodio)
    fin = False
    while not fin:
        a = elegir_accion(Q, s, eps, rng)
        s2, r, term, trunc, _ = env.step(a)
        Q[s, a] = actualizar_q(Q[s, a], r, Q[s2].max(), alfa, gamma, terminal=term)
        s, fin = s2, term or trunc

print(np.argmax(Q, axis=1).reshape(4, 4))  # 0:izq 1:abajo 2:der 3:arriba
""",
        "comprobacion": """
assert Q.shape == (16, 4)
assert Q.max() > 0.9, "la acción que entra a la meta tiene que valer cerca de 1"
assert (Q[[5, 7, 11, 12, 15]] == 0).all(), "los agujeros y la meta son finales: nunca se actualizan"
""",
    }),
    ("ejercicio", {
        "consigna": """
Leé la política aprendida. Escribí `recorrer(Q)`, que sale del estado 0 con `env.reset(seed=0)`, sigue siempre la acción de mayor Q (sin explorar) y devuelve la lista de estados visitados, incluido el inicial. Cortá a los 20 pasos por si la política da vueltas.

Después calculá el valor de la salida, `max Q[0]`. Si la meta está a 6 pasos y solo la última transición da recompensa 1, ¿cuánto debería valer con γ = 0,95?
""",
        "inicio": """
FLECHAS = np.array(["←", "↓", "→", "↑"])

def recorrer(Q):
    s, _ = env.reset(seed=0)
    estados = [s]
    for _ in range(20):
        ...
    return estados

camino = recorrer(Q)
print("camino:", camino, "| pasos:", len(camino) - 1)
print(FLECHAS[np.argmax(Q, axis=1)].reshape(4, 4))
valor_salida = ...
print(f"V(salida) = {valor_salida:.3f} | esperado: {0.95 ** 5:.3f}")
""",
        "solucion": """
FLECHAS = np.array(["←", "↓", "→", "↑"])

def recorrer(Q):
    s, _ = env.reset(seed=0)
    estados = [s]
    for _ in range(20):
        s, r, term, trunc, _ = env.step(int(np.argmax(Q[s])))
        estados.append(s)
        if term or trunc:
            break
    return estados

camino = recorrer(Q)
print("camino:", camino, "| pasos:", len(camino) - 1)
print(FLECHAS[np.argmax(Q, axis=1)].reshape(4, 4))
valor_salida = Q[0].max()
print(f"V(salida) = {valor_salida:.3f} | esperado: {0.95 ** 5:.3f}")
""",
        "comprobacion": """
assert camino[0] == 0 and camino[-1] == 15, "la política tiene que llegar a la meta (estado 15)"
assert len(camino) - 1 == 6, "el camino más corto tiene 6 pasos"
assert not set(camino) & {5, 7, 11, 12}, "no puede pasar por un agujero"
assert abs(valor_salida - 0.95 ** 5) < 0.02
""",
    }),
    ("md", """
**Para probar en casa:** repetí el entrenamiento con `is_slippery=True`. El agente se resbala y no siempre va hacia donde elige. ¿Alcanzan 3.000 episodios? ¿Cambia la política cerca de los agujeros?

## Explicar el modelo de prioridad con SHAP

Generamos reclamos de Conecta con una regla de urgencia **conocida**: más horas de corte y más reclamos previos suben la urgencia, más velocidad medida la baja, y la antigüedad no influye. Así podemos comprobar si SHAP recupera esa relación.
"""),
    ("code", """
import warnings
import pandas as pd
warnings.filterwarnings("ignore", message="IProgress not found")   # aviso de tqdm al importar shap
import shap
from sklearn.ensemble import GradientBoostingClassifier

rng = np.random.default_rng(0)
n = 3000
X = pd.DataFrame({"horas_corte": rng.exponential(6, n),
                  "reclamos_90d": rng.poisson(1, n),
                  "velocidad_pct": rng.uniform(10, 100, n),
                  "antiguedad_meses": rng.integers(1, 120, n)})
logit = (0.25 * X.horas_corte + 0.6 * X.reclamos_90d
         - 0.03 * X.velocidad_pct - 1.0)
y = rng.random(n) < 1 / (1 + np.exp(-logit))

modelo = GradientBoostingClassifier(random_state=0).fit(X, y)
print(f"{y.mean():.0%} de urgentes")
"""),
    ("ejercicio", {
        "consigna": """
Creá un `shap.TreeExplainer` para el modelo y calculá los valores de los primeros 500 reclamos. En un boosting, los aportes están en **log-odds**. Graficá el `waterfall` del reclamo 74 y el `beeswarm` del conjunto.

Después verificá la **aditividad**: el valor base más la suma de los aportes del reclamo 74 tiene que dar exactamente su log-odds. Pasalo a probabilidad con la función logística y comparalo con `modelo.predict_proba`.
""",
        "inicio": """
explicador = ...
sv = ...                                # valores de X.iloc[:500]
i = 74
shap.plots.waterfall(sv[i])
shap.plots.beeswarm(sv)

log_odds_74 = ...                       # base + suma de aportes
p_74 = ...                              # 1 / (1 + e^(−log-odds))
print(f"log-odds {log_odds_74:.2f} | p = {p_74:.2f} | modelo: {modelo.predict_proba(X.iloc[[i]])[0, 1]:.2f}")
""",
        "solucion": """
explicador = shap.TreeExplainer(modelo)
sv = explicador(X.iloc[:500])           # valores de X.iloc[:500]
i = 74
shap.plots.waterfall(sv[i])
shap.plots.beeswarm(sv)

log_odds_74 = sv.base_values[i] + sv.values[i].sum()   # base + suma de aportes
p_74 = 1 / (1 + np.exp(-log_odds_74))                  # 1 / (1 + e^(−log-odds))
print(f"log-odds {log_odds_74:.2f} | p = {p_74:.2f} | modelo: {modelo.predict_proba(X.iloc[[i]])[0, 1]:.2f}")
""",
        "comprobacion": """
assert sv.values.shape == (500, 4)
assert abs(log_odds_74 - modelo.decision_function(X.iloc[[i]])[0]) < 1e-6, "base + aportes = log-odds del modelo"
assert abs(p_74 - modelo.predict_proba(X.iloc[[i]])[0, 1]) < 1e-6
media_abs = np.abs(sv.values).mean(axis=0)
assert X.columns[np.argmin(media_abs)] == "antiguedad_meses", "la antigüedad no está en la regla: debería pesar lo menos"
""",
    }),
    ("ejercicio", {
        "consigna": """
Armá el **registro de decisión** de un reclamo. `registrar(i)` devuelve un diccionario con:

- `reclamo` (el índice) y `versiones` (usá `VERSIONES`);
- `entrada`: las variables del reclamo, redondeadas a 1 decimal;
- `p`: la probabilidad de urgencia, redondeada a 2 decimales;
- `accion` y `regla`: `visita_prioritaria` con R4 si p ≥ 0,20; si no, `diagnostico_remoto` con R5;
- `supervision`: `"revisión humana"` si p está en la zona gris [0,10; 0,35), si no `"automática"`;
- `shap`: los 3 aportes de mayor valor absoluto, como `{variable: aporte}` redondeado a 2 decimales.

Todo tiene que poder guardarse como JSON: convertí los números de NumPy con `float` o `int`.
""",
        "inicio": """
import json

VERSIONES = {"modelo": "prioridad-v7", "reglas": "v12", "umbral": 0.20}

def registrar(i):
    p_i = float(modelo.predict_proba(X.iloc[[i]])[0, 1])
    top = np.argsort(-np.abs(sv.values[i]))[:3]
    accion, regla = ...
    return {
        "reclamo": i,
        "versiones": VERSIONES,
        "entrada": ...,
        "p": ...,
        "accion": accion,
        "regla": regla,
        "supervision": ...,
        "shap": ...,
    }

print(json.dumps(registrar(74), ensure_ascii=False, indent=2))
""",
        "solucion": """
import json

VERSIONES = {"modelo": "prioridad-v7", "reglas": "v12", "umbral": 0.20}

def registrar(i):
    p_i = float(modelo.predict_proba(X.iloc[[i]])[0, 1])
    top = np.argsort(-np.abs(sv.values[i]))[:3]
    accion, regla = (("visita_prioritaria", "R4") if p_i >= VERSIONES["umbral"]
                     else ("diagnostico_remoto", "R5"))
    return {
        "reclamo": i,
        "versiones": VERSIONES,
        "entrada": {c: round(float(v), 1) for c, v in X.iloc[i].items()},
        "p": round(p_i, 2),
        "accion": accion,
        "regla": regla,
        "supervision": "revisión humana" if 0.10 <= p_i < 0.35 else "automática",
        "shap": {X.columns[j]: round(float(sv.values[i, j]), 2) for j in top},
    }

print(json.dumps(registrar(74), ensure_ascii=False, indent=2))
""",
        "comprobacion": """
reg = registrar(74)
json.dumps(reg)                                      # falla si quedó algún tipo de NumPy no serializable
assert reg["p"] == 0.76 and reg["accion"] == "visita_prioritaria" and reg["regla"] == "R4"
assert reg["supervision"] == "automática"
assert list(reg["shap"]) == ["horas_corte", "reclamos_90d", "velocidad_pct"]
assert reg["shap"]["velocidad_pct"] < 0, "una velocidad alta indica que el servicio funciona: resta urgencia"
grises = [k for k in range(500) if registrar(k)["supervision"] == "revisión humana"]
assert all(0.10 <= registrar(k)["p"] <= 0.35 for k in grises)
print(f"{len(grises)} de 500 reclamos van a revisión humana ({len(grises) / 500:.0%})")
""",
    }),
    ("md", """
## Antes de irte

- SHAP explica qué usó el modelo, no qué causa la urgencia en el mundo real.
- Para la Entrega 4, sumá a tu motor de decisión la zona gris con escalamiento a una persona y este registro, con las versiones y los tres mayores aportes SHAP de cada decisión.
- Repasá umbral por costos, humano en el circuito, Q-learning y SHAP: entran en el parcial 2, en la semana 14.
"""),
]
