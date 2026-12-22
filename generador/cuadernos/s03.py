TITULO = "Representación del conocimiento y sistemas expertos"

DEMO = [
    ("md", """
## 1. Modus ponens con una tabla de verdad

Una regla de inferencia es **válida** si, en todas las situaciones donde las premisas son verdaderas, la conclusión también lo es. Con tres proposiciones de Conecta (S: sin servicio, M: módem funciona, E: falla externa) podemos revisar las 8 situaciones posibles.
"""),
    ("code", """
from itertools import product
import pandas as pd

def implica(p, q):
    return (not p) or q

filas = []
for S, M, E in product([False, True], repeat=3):
    filas.append({"S": S, "M": M, "E": E,
                  "S ∧ M": S and M,
                  "S ∧ M → E": implica(S and M, E)})
tabla = pd.DataFrame(filas)
tabla
"""),
    ("code", """
# Modus ponens: premisas S ∧ M y (S ∧ M → E); conclusión E
premisas = tabla["S ∧ M"] & tabla["S ∧ M → E"]
print("Situaciones con las premisas verdaderas:", premisas.sum())
print("¿En todas ellas E es verdadera?", tabla.loc[premisas, "E"].all())

# Falacia de afirmar el consecuente: de E y (S ∧ M → E), ¿se deduce S ∧ M?
premisas2 = tabla["E"] & tabla["S ∧ M → E"]
print("\\n¿Afirmar el consecuente es válido?", tabla.loc[premisas2, "S ∧ M"].all())
tabla[premisas2]
"""),
    ("md", """
**Para preguntar al curso:** si sabemos que hay una falla externa, ¿podemos concluir que el cliente está sin servicio y con el módem bien? La tabla muestra contraejemplos: la falla puede existir y el cliente no haber reclamado. Un motor de reglas solo usa inferencias válidas, como el modus ponens.
"""),
    ("md", """
## 2. Una regla de primer orden contra miles de proposiciones

En lógica proposicional necesitamos una proposición por cliente: `afectado_ana`, `afectado_luis`... En primer orden escribimos una sola regla:

∀x ∀z (ViveEn(x, z) ∧ CorteMasivo(z) → Afectado(x))
"""),
    ("code", """
import numpy as np

rng = np.random.default_rng(0)
barrios = [f"barrio_{i:02d}" for i in range(20)]
vive_en = {f"cliente_{i:04d}": rng.choice(barrios) for i in range(5000)}   # hechos ViveEn(x, z)
vive_en["ana"] = "barrio_norte"
corte_masivo = {"barrio_norte", "barrio_03", "barrio_11"}                  # hechos CorteMasivo(z)

# La regla, aplicada a todos los x y z a la vez
afectados = {x for x, z in vive_en.items() if z in corte_masivo}

print("Clientes:", len(vive_en), "· afectados:", len(afectados), "· ¿Ana?", "ana" in afectados)
print("Reglas en primer orden: 1")
print("Reglas proposicionales equivalentes (una por par cliente-barrio):", len(vive_en) * (len(barrios) + 1))
"""),
    ("md", """
**Para comentar:** la versión proposicional necesita una regla por cada par cliente-barrio, y hay que reescribirla cada vez que entra un cliente nuevo. La de primer orden no cambia.
"""),
    ("md", """
## 3. Red semántica, marcos y herencia

Guardamos la red de la diapositiva como un grafo. Cada nodo es además un **marco** con atributos. Si un nodo no tiene un atributo, lo **hereda** siguiendo los arcos `es un`.
"""),
    ("code", """
import networkx as nx
import matplotlib.pyplot as plt

red = nx.DiGraph()
arcos = [("Reclamo #9001", "Reclamo técnico", "es un"), ("Reclamo técnico", "Reclamo", "es un"),
         ("Reclamo #9001", "Cliente Ana", "reportado por"), ("Cliente Ana", "Barrio Norte", "vive en"),
         ("Barrio Norte", "Nodo N12", "servido por"), ("Nodo N12", "Corte masivo", "tiene")]
for s, o, rel in arcos:
    red.add_edge(s, o, rel=rel)

# Marcos: atributos propios de cada nodo (los de las clases funcionan como valores por defecto)
marcos = {
    "Reclamo": {"canal": "teléfono", "estado": "abierto", "plazo_horas": 48},
    "Reclamo técnico": {"plazo_horas": 24, "area": "red"},
    "Reclamo #9001": {"canal": "app"},
}

def valor(nodo, atributo):
    \"\"\"Busca el atributo en el marco; si no está, sube por los arcos 'es un'.\"\"\"
    while nodo is not None:
        if atributo in marcos.get(nodo, {}):
            return marcos[nodo][atributo], nodo
        padres = [o for _, o, d in red.out_edges(nodo, data=True) if d["rel"] == "es un"]
        nodo = padres[0] if padres else None
    return None, None

for atributo in ["canal", "plazo_horas", "estado", "area", "prioridad"]:
    v, origen = valor("Reclamo #9001", atributo)
    print(f"{atributo:12s} = {v!s:9s} (de: {origen})")
"""),
    ("code", """
pos = {"Reclamo #9001": (0, 1), "Reclamo técnico": (2, 1), "Reclamo": (4, 1), "Cliente Ana": (0, 0),
       "Barrio Norte": (2, 0), "Nodo N12": (4, 0), "Corte masivo": (4, -1)}
plt.figure(figsize=(8, 3.5))
nx.draw_networkx(red, pos, node_color="#cde", node_size=2600, font_size=8, arrowsize=15)
nx.draw_networkx_edge_labels(red, pos, edge_labels=nx.get_edge_attributes(red, "rel"), font_size=8)
plt.axis("off"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para preguntar al curso:** el reclamo #9001 no dice su plazo, pero lo "sabe": 24 horas, heredado de *Reclamo técnico*, que pisa las 48 de *Reclamo*. ¿Qué pasaría si un nodo fuera, a la vez, de dos clases con valores distintos? (Herencia múltiple: hay que definir cuál gana.)
"""),
    ("md", """
## 4. Por qué existe Rete

El motor del laboratorio revisa **todas** las reglas en cada pasada. Contamos cuántas veces evalúa una regla, en bases de reglas generadas al azar de distinto tamaño, y lo comparamos con un motor que, como Rete, solo revisa las reglas que mencionan el hecho que acaba de cambiar.
"""),
    ("code", """
def base_al_azar(n_reglas, semilla=0):
    rng = np.random.default_rng(semilla)
    reglas = []
    for i in range(n_reglas):
        conds = set(f"h{j}" for j in rng.choice(10 + i, size=2, replace=False))
        reglas.append((f"R{i}", conds, f"h{10 + i}"))        # cada regla concluye un hecho nuevo
    orden = rng.permutation(n_reglas)                         # el experto no las escribe en orden
    return [reglas[i] for i in orden], {f"h{j}" for j in range(10)}

def ingenuo(hechos, reglas):
    hechos, evaluaciones, nuevo = set(hechos), 0, True
    while nuevo:
        nuevo = False
        for nombre, conds, concl in reglas:
            evaluaciones += 1
            if conds <= hechos and concl not in hechos:
                hechos.add(concl); nuevo = True
    return hechos, evaluaciones

def indexado(hechos, reglas):
    indice = {}                                   # hecho -> reglas que lo usan como condición
    for r in reglas:
        for c in r[1]:
            indice.setdefault(c, []).append(r)
    conocidos, evaluaciones, pendientes = set(hechos), 0, list(hechos)
    while pendientes:
        h = pendientes.pop()
        for nombre, conds, concl in indice.get(h, []):   # solo lo que este hecho puede cambiar
            evaluaciones += 1
            if conds <= conocidos and concl not in conocidos:
                conocidos.add(concl); pendientes.append(concl)
    return conocidos, evaluaciones

tamaños = [50, 100, 200, 400, 800]
res = []
for n_r in tamaños:
    reglas, hechos0 = base_al_azar(n_r)
    h1, e1 = ingenuo(hechos0, reglas)
    h2, e2 = indexado(hechos0, reglas)
    assert h1 == h2                               # las dos deducen exactamente lo mismo
    res.append((n_r, e1, e2))
res = pd.DataFrame(res, columns=["reglas", "ingenuo", "indexado"]).set_index("reglas")
res
"""),
    ("code", """
res.plot(marker="o", logy=True, figsize=(6, 3.2), title="Evaluaciones de reglas hasta terminar")
plt.ylabel("Evaluaciones (escala log)"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:** los dos motores deducen los mismos hechos, pero el ingenuo hace muchísimas más evaluaciones y la diferencia crece con la base. Rete va más allá: comparte condiciones repetidas entre reglas y guarda las coincidencias parciales. A cambio, gasta más memoria.
"""),
]

GUIA = [
    ("md", """
En este laboratorio programamos un motor de reglas propio para diagnosticar reclamos de Conecta: primero hacia adelante, después hacia atrás, con traza para explicar cada conclusión. Las reglas son **datos**, no código: una lista que se puede revisar con un experto.

> La librería `experta`, inspirada en CLIPS, no funciona con las versiones recientes de Python (usa `collections.Mapping`, que ya no existe). Por eso escribimos el motor nosotros: además, así se entiende qué hace por dentro.
"""),
    ("ejercicio", {
        "consigna": """
Completá la base de reglas de Conecta. Cada regla es una tupla `(nombre, condiciones, conclusión)`, con las condiciones como un `set`.

| Regla | SI | ENTONCES |
| --- | --- | --- |
| R1 | sin_servicio Y modem_ok | falla_externa |
| R2 | falla_externa Y vecinos_sin_servicio | corte_masivo |
| R3 | corte_masivo | prioridad_alta |
| R4 | corte_masivo | avisar_zona |
| R5 | lentitud Y wifi_saturado | cambiar_canal_wifi |
""",
        "inicio": """
REGLAS = [  # (nombre, condiciones, conclusión)
    ("R1", {"sin_servicio", "modem_ok"}, "falla_externa"),
    ...
]
HECHOS_ANA = {"sin_servicio", "modem_ok", "vecinos_sin_servicio"}
""",
        "solucion": """
REGLAS = [  # (nombre, condiciones, conclusión)
    ("R1", {"sin_servicio", "modem_ok"}, "falla_externa"),
    ("R2", {"falla_externa", "vecinos_sin_servicio"}, "corte_masivo"),
    ("R3", {"corte_masivo"}, "prioridad_alta"),
    ("R4", {"corte_masivo"}, "avisar_zona"),
    ("R5", {"lentitud", "wifi_saturado"}, "cambiar_canal_wifi"),
]
HECHOS_ANA = {"sin_servicio", "modem_ok", "vecinos_sin_servicio"}
""",
        "comprobacion": """
assert [r[0] for r in REGLAS] == ["R1", "R2", "R3", "R4", "R5"]
assert all(isinstance(c, set) for _, c, _ in REGLAS), "las condiciones van en un set"
assert REGLAS[1] == ("R2", {"falla_externa", "vecinos_sin_servicio"}, "corte_masivo")
assert REGLAS[4][2] == "cambiar_canal_wifi"
""",
    }),
    ("ejercicio", {
        "consigna": """
Implementá el **encadenamiento hacia adelante**: `adelante(hechos, reglas)` recorre las reglas en orden y dispara cada una cuyas condiciones estén todas en los hechos (`conds <= hechos`) y cuya conclusión todavía no se conozca. Repite pasadas hasta que una no agregue nada. Devuelve los hechos finales y la **traza**, una lista de textos con la forma `"R1: ['modem_ok', 'sin_servicio'] -> falla_externa"`.
""",
        "inicio": """
def adelante(hechos, reglas):
    hechos, traza, nuevo = set(hechos), [], True
    while nuevo:                     # hasta que no se agregue nada
        nuevo = False
        for nombre, conds, concl in reglas:
            ...
    return hechos, traza

hechos, traza = adelante(HECHOS_ANA, REGLAS)
print("\\n".join(traza))
""",
        "solucion": """
def adelante(hechos, reglas):
    hechos, traza, nuevo = set(hechos), [], True
    while nuevo:                     # hasta que no se agregue nada
        nuevo = False
        for nombre, conds, concl in reglas:
            if conds <= hechos and concl not in hechos:
                hechos.add(concl)
                traza.append(f"{nombre}: {sorted(conds)} -> {concl}")
                nuevo = True
    return hechos, traza

hechos, traza = adelante(HECHOS_ANA, REGLAS)
print("\\n".join(traza))
""",
        "comprobacion": """
assert [t.split(":")[0] for t in traza] == ["R1", "R2", "R3", "R4"]
assert traza[0] == "R1: ['modem_ok', 'sin_servicio'] -> falla_externa"
assert {"prioridad_alta", "avisar_zona"} <= hechos and "cambiar_canal_wifi" not in hechos
# La pregunta 1 de la clase: con solo sin_servicio y modem_ok
assert adelante({"sin_servicio", "modem_ok"}, REGLAS)[0] == {"sin_servicio", "modem_ok", "falla_externa"}
assert HECHOS_ANA == {"sin_servicio", "modem_ok", "vecinos_sin_servicio"}, "no modifiques los hechos de entrada"
""",
    }),
    ("ejercicio", {
        "consigna": """
El motor anterior dispara varias reglas en una misma pasada. Un motor de producción clásico trabaja por **ciclos**: en cada ciclo arma el conjunto de reglas aplicables (el *conjunto conflicto*), elige **una** y la dispara. Escribí `adelante_por_ciclos(hechos, reglas)`, que resuelve el conflicto eligiendo la primera aplicable en el orden de la base y devuelve una lista de tuplas `(ciclo, aplicables, disparada, hecho_nuevo)`. Tiene que reproducir la tabla "Hacia adelante, paso a paso" de la clase.
""",
        "inicio": """
def adelante_por_ciclos(hechos, reglas):
    hechos, ciclos = set(hechos), []
    while True:
        aplicables = ...
        if not aplicables:
            break
        nombre, conds, concl = ...      # resolución del conflicto: la primera en el orden
        ...
    return ciclos

for fila in adelante_por_ciclos(HECHOS_ANA, REGLAS):
    print(fila)
""",
        "solucion": """
def adelante_por_ciclos(hechos, reglas):
    hechos, ciclos = set(hechos), []
    while True:
        aplicables = [r for r in reglas if r[1] <= hechos and r[2] not in hechos]
        if not aplicables:
            break
        nombre, conds, concl = aplicables[0]      # resolución del conflicto: la primera en el orden
        hechos.add(concl)
        ciclos.append((len(ciclos) + 1, [r[0] for r in aplicables], nombre, concl))
    return ciclos

for fila in adelante_por_ciclos(HECHOS_ANA, REGLAS):
    print(fila)
""",
        "comprobacion": """
assert adelante_por_ciclos(HECHOS_ANA, REGLAS) == [
    (1, ["R1"], "R1", "falla_externa"),
    (2, ["R2"], "R2", "corte_masivo"),
    (3, ["R3", "R4"], "R3", "prioridad_alta"),
    (4, ["R4"], "R4", "avisar_zona"),
]
assert adelante_por_ciclos({"lentitud"}, REGLAS) == []
""",
    }),
    ("ejercicio", {
        "consigna": """
Implementá el **encadenamiento hacia atrás**: `atras(meta, hechos, reglas, nivel=0)` devuelve `True` si la meta es un hecho, o si alguna regla la concluye y **todas** sus condiciones se prueban recursivamente (recorrelas con `sorted(conds)`). Imprimí cada submeta con una sangría de dos espacios por nivel, como en la diapositiva, y una línea `"<meta>: probado con <regla>"` cuando se prueba con una regla.
""",
        "inicio": """
def atras(meta, hechos, reglas, nivel=0):
    sangria = "  " * nivel
    print(f"{sangria}¿{meta}?")
    if meta in hechos:               # ya es un hecho conocido
        return True
    for nombre, conds, concl in reglas:
        ...
    return False                     # ninguna regla lo prueba

print(atras("prioridad_alta", HECHOS_ANA, REGLAS))
""",
        "solucion": """
def atras(meta, hechos, reglas, nivel=0):
    sangria = "  " * nivel
    print(f"{sangria}¿{meta}?")
    if meta in hechos:               # ya es un hecho conocido
        return True
    for nombre, conds, concl in reglas:
        if concl == meta and all(atras(c, hechos, reglas, nivel + 1) for c in sorted(conds)):
            print(f"{sangria}{meta}: probado con {nombre}")
            return True
    return False                     # ninguna regla lo prueba

print(atras("prioridad_alta", HECHOS_ANA, REGLAS))
""",
        "comprobacion": """
import io, contextlib
salida = io.StringIO()
with contextlib.redirect_stdout(salida):
    assert atras("prioridad_alta", HECHOS_ANA, REGLAS) is True
    assert atras("cambiar_canal_wifi", HECHOS_ANA, REGLAS) is False
    assert atras("corte_masivo", {"sin_servicio", "modem_ok"}, REGLAS) is False
texto = salida.getvalue()
assert "  ¿corte_masivo?" in texto and "falla_externa: probado con R1" in texto
assert "avisar_zona" not in texto, "hacia atrás nunca visita R4: no sirve para la meta"
""",
    }),
    ("md", """
## Preguntar al operador

En un diagnóstico guiado, el sistema no conoce todos los hechos de antemano. Cuando una submeta no es un hecho y **ninguna regla la concluye**, se la pregunta al operador. En el notebook simulamos al operador con un diccionario de respuestas, para que el código corra sin `input()`.
"""),
    ("code", """
def operador(respuestas):
    \"\"\"Devuelve una función que responde preguntas y la lista donde quedan registradas.\"\"\"
    preguntas = []
    def preguntar(hecho):
        preguntas.append(hecho)
        return respuestas.get(hecho, False)
    return preguntar, preguntas
"""),
    ("ejercicio", {
        "consigna": """
Escribí `atras_preguntando(meta, hechos, reglas, preguntar)`. Funciona como `atras` (sin imprimir), con dos cambios:

- si ninguna regla concluye la meta, llama a `preguntar(meta)`; si la respuesta es `True`, agrega la meta a `hechos` y devuelve `True`;
- cuando prueba una meta con una regla, también la agrega a `hechos`, para no volver a probarla.

Fijate en la segunda prueba: si el módem **no** funciona, ¿hace falta preguntar por los vecinos?
""",
        "inicio": """
def atras_preguntando(meta, hechos, reglas, preguntar):
    if meta in hechos:
        return True
    reglas_meta = [r for r in reglas if r[2] == meta]
    if not reglas_meta:
        ...
    for nombre, conds, concl in reglas_meta:
        ...
    return False

preguntar, preguntas = operador({"modem_ok": True, "vecinos_sin_servicio": True})
print(atras_preguntando("prioridad_alta", {"sin_servicio"}, REGLAS, preguntar), preguntas)

preguntar, preguntas = operador({"modem_ok": False})
print(atras_preguntando("prioridad_alta", {"sin_servicio"}, REGLAS, preguntar), preguntas)
""",
        "solucion": """
def atras_preguntando(meta, hechos, reglas, preguntar):
    if meta in hechos:
        return True
    reglas_meta = [r for r in reglas if r[2] == meta]
    if not reglas_meta:
        if preguntar(meta):
            hechos.add(meta)
            return True
        return False
    for nombre, conds, concl in reglas_meta:
        if all(atras_preguntando(c, hechos, reglas, preguntar) for c in sorted(conds)):
            hechos.add(meta)
            return True
    return False

preguntar, preguntas = operador({"modem_ok": True, "vecinos_sin_servicio": True})
print(atras_preguntando("prioridad_alta", {"sin_servicio"}, REGLAS, preguntar), preguntas)

preguntar, preguntas = operador({"modem_ok": False})
print(atras_preguntando("prioridad_alta", {"sin_servicio"}, REGLAS, preguntar), preguntas)
""",
        "comprobacion": """
p, q = operador({"modem_ok": True, "vecinos_sin_servicio": True})
h = {"sin_servicio"}
assert atras_preguntando("prioridad_alta", h, REGLAS, p) and q == ["modem_ok", "vecinos_sin_servicio"]
assert {"falla_externa", "corte_masivo", "prioridad_alta"} <= h
p, q = operador({"modem_ok": False})
assert not atras_preguntando("prioridad_alta", {"sin_servicio"}, REGLAS, p)
assert q == ["modem_ok"], "si R1 falla, R2 ya no puede cumplirse: no se pregunta por los vecinos"
p, q = operador({})
assert atras_preguntando("falla_externa", {"sin_servicio", "modem_ok"}, REGLAS, p) and q == []
""",
    }),
    ("ejercicio", {
        "consigna": """
Escribí tres pruebas automáticas, una por reclamo, con el estilo de `pytest` (funciones que empiezan con `test_` y usan `assert`):

- `test_corte_masivo`: los hechos de Ana deducen `prioridad_alta` y `avisar_zona`;
- `test_falla_individual`: con `sin_servicio` y `modem_ok`, se deduce `falla_externa` pero **no** `corte_masivo`;
- `test_wifi`: con `lentitud` y `wifi_saturado`, se deduce `cambiar_canal_wifi` y la traza tiene una sola regla, R5.

En el repositorio del grupo, estas funciones van en `tests/test_motor.py` y se corren con `pytest` desde la terminal. Acá las llamamos a mano.
""",
        "inicio": """
def test_corte_masivo():
    ...

def test_falla_individual():
    ...

def test_wifi():
    ...

for prueba in [test_corte_masivo, test_falla_individual, test_wifi]:
    prueba()
    print("OK", prueba.__name__)
""",
        "solucion": """
def test_corte_masivo():
    hechos, _ = adelante(HECHOS_ANA, REGLAS)
    assert {"prioridad_alta", "avisar_zona"} <= hechos

def test_falla_individual():
    hechos, _ = adelante({"sin_servicio", "modem_ok"}, REGLAS)
    assert "falla_externa" in hechos
    assert "corte_masivo" not in hechos

def test_wifi():
    hechos, traza = adelante({"lentitud", "wifi_saturado"}, REGLAS)
    assert "cambiar_canal_wifi" in hechos
    assert len(traza) == 1 and traza[0].startswith("R5")

for prueba in [test_corte_masivo, test_falla_individual, test_wifi]:
    prueba()
    print("OK", prueba.__name__)
""",
        "comprobacion": """
# Una prueba tiene que fallar si el motor está mal: la probamos con una base sin R2
import copy
REGLAS_ORIGINALES = copy.deepcopy(REGLAS)
REGLAS[:] = [r for r in REGLAS if r[0] != "R2"]
try:
    test_corte_masivo()
    detecta = False
except AssertionError:
    detecta = True
finally:
    REGLAS[:] = REGLAS_ORIGINALES
assert detecta, "test_corte_masivo tendría que fallar si falta R2"
test_falla_individual(); test_wifi()
""",
    }),
    ("md", """
## Verificar la base de reglas

Una base de reglas también tiene errores, y no los detecta Python. Dos anomalías se encuentran mirando solo la estructura:

- **Circularidad**: una conclusión termina siendo su propia condición. Si armamos un grafo con un arco de cada condición a la conclusión de su regla, es un ciclo.
- **Regla muerta**: tiene una condición que nunca puede cumplirse, porque no es un hecho de entrada posible ni la concluye ninguna regla.
"""),
    ("ejercicio", {
        "consigna": "Escribí `verificar(reglas, entradas)`, que devuelve un diccionario con `\"ciclos\"` (lista de ciclos, con `nx.simple_cycles` sobre el grafo de dependencias) y `\"muertas\"` (lista con los nombres de las reglas muertas). `entradas` es el conjunto de hechos que pueden venir del reclamo. Probala con la base de Conecta y con una base con dos reglas defectuosas.",
        "inicio": """
import networkx as nx

ENTRADAS = {"sin_servicio", "modem_ok", "vecinos_sin_servicio", "lentitud", "wifi_saturado"}

def verificar(reglas, entradas):
    G = nx.DiGraph()
    ...
    conclusiones = ...
    muertas = ...
    return {"ciclos": ..., "muertas": muertas}

DEFECTUOSA = REGLAS + [
    ("R6", {"corte_masivo"}, "falla_externa"),       # circular: falla_externa -> corte_masivo -> falla_externa
    ("R7", {"tormenta"}, "prioridad_alta"),          # muerta: nadie carga 'tormenta'
]
print(verificar(REGLAS, ENTRADAS))
print(verificar(DEFECTUOSA, ENTRADAS))
""",
        "solucion": """
import networkx as nx

ENTRADAS = {"sin_servicio", "modem_ok", "vecinos_sin_servicio", "lentitud", "wifi_saturado"}

def verificar(reglas, entradas):
    G = nx.DiGraph()
    for nombre, conds, concl in reglas:
        for c in conds:
            G.add_edge(c, concl, regla=nombre)
    conclusiones = {concl for _, _, concl in reglas}
    muertas = [nombre for nombre, conds, _ in reglas
               if any(c not in entradas and c not in conclusiones for c in conds)]
    return {"ciclos": list(nx.simple_cycles(G)), "muertas": muertas}

DEFECTUOSA = REGLAS + [
    ("R6", {"corte_masivo"}, "falla_externa"),       # circular: falla_externa -> corte_masivo -> falla_externa
    ("R7", {"tormenta"}, "prioridad_alta"),          # muerta: nadie carga 'tormenta'
]
print(verificar(REGLAS, ENTRADAS))
print(verificar(DEFECTUOSA, ENTRADAS))
""",
        "comprobacion": """
assert verificar(REGLAS, ENTRADAS) == {"ciclos": [], "muertas": []}
v = verificar(DEFECTUOSA, ENTRADAS)
assert v["muertas"] == ["R7"]
assert len(v["ciclos"]) == 1 and set(v["ciclos"][0]) == {"falla_externa", "corte_masivo"}
""",
    }),
    ("md", """
## Para entregar / para pensar

- Subí `motor_reglas.py` y `tests/test_motor.py` al repositorio del grupo.
- Escribí **diez reglas de tu dominio** como datos, con la fuente de cada una (una norma, un experto, un manual), y corré `verificar` sobre ellas.
- ¿Cómo detectarías una **contradicción**, por ejemplo `SI corte_masivo ENTONCES prioridad_baja` junto a R3? ¿Qué información le falta a la base para saber que `prioridad_alta` y `prioridad_baja` son incompatibles?
- En `adelante_por_ciclos`, cambiá la resolución de conflictos para elegir la regla con **más condiciones** (la más específica). ¿Cambia algo con la base de Conecta?
"""),
]
