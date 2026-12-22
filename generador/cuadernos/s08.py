TITULO = "Arquitecturas de despliegue y modelos como servicio"

DEMO = [
    ("md", """
## 1. Latencia, tamaño y forma de servir

La API de prioridad de Conecta tiene un requisito: **300 ms de latencia p95** por predicción. Entrenamos el mismo pipeline con cuatro modelos de distinto tamaño y medimos, para cada uno:

- el tamaño del archivo serializado con `joblib`,
- la latencia de **un** reclamo (tiempo real): mediana y percentil 95,
- el tiempo de **cargar** el archivo,
- el costo por reclamo, en microsegundos, cuando se predicen 1.000 juntos (lote).

**Antes de correr, preguntá al curso:** ¿cuánto más lento creen que es el bosque de 1.000 árboles que la logística? ¿Y cuánto más pesado?
"""),
    ("code", """
import io
import time
import warnings
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
warnings.filterwarnings("ignore")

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
NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]
X, y = df[NUM + CAT], df["urgente"]

def preprocesador():
    return ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                              OneHotEncoder(handle_unknown="ignore")), CAT)])

candidatos = {
    "Logística": LogisticRegression(max_iter=1000),
    "Bosque 30": RandomForestClassifier(30, min_samples_leaf=5, random_state=0),
    "Bosque 300": RandomForestClassifier(300, min_samples_leaf=5, random_state=0),
    "Bosque 1000": RandomForestClassifier(1000, min_samples_leaf=5, random_state=0),
}
filas = []
for nombre, clf in candidatos.items():
    modelo = make_pipeline(preprocesador(), clf).fit(X, y)
    archivo = io.BytesIO(); joblib.dump(modelo, archivo)
    uno = X.head(1)
    lat = []
    for _ in range(50):                                   # 50 pedidos de un reclamo
        t0 = time.perf_counter(); modelo.predict_proba(uno)
        lat.append((time.perf_counter() - t0) * 1000)
    archivo.seek(0); t0 = time.perf_counter(); joblib.load(archivo)
    carga = (time.perf_counter() - t0) * 1000
    t0 = time.perf_counter(); modelo.predict_proba(X.head(1000))
    lote = (time.perf_counter() - t0) * 1000 / 1000
    filas.append({"modelo": nombre, "KB": archivo.tell() / 1e3, "p50_ms": np.percentile(lat, 50),
                  "p95_ms": np.percentile(lat, 95), "carga_ms": carga, "lote_us_por_reclamo": lote * 1000})
tabla = pd.DataFrame(filas).set_index("modelo").round(1)
tabla
"""),
    ("code", """
fig, ax = plt.subplots(figsize=(8, 3.2))
pos = np.arange(len(tabla))
ax.barh(pos + 0.2, tabla["p95_ms"], height=0.4, label="Modelo cargado al iniciar", color="#0f6fc6")
ax.barh(pos - 0.2, tabla["p95_ms"] + tabla["carga_ms"], height=0.4,
        label="Modelo cargado en cada pedido", color="#9bb")
ax.axvline(300, color="crimson", linestyle="--", label="Requisito p95: 300 ms")
ax.set_yticks(pos, tabla.index); ax.set_xlabel("Milisegundos por pedido (p95)")
ax.legend(loc="lower right"); plt.tight_layout(); plt.show()
"""),
    ("md", """
**Para comentar en clase:**

- Con el modelo ya cargado, todos cumplen holgado. Pero el bosque grande pesa miles de veces más que la logística y es más de diez veces más lento, y el AUC no mejora (lo vimos en la semana 5).
- Si el servicio lee el archivo en cada pedido, la latencia del bosque grande se multiplica y se come buena parte de los 300 ms antes de sumar la red. Por eso en `main.py` el modelo se carga **una sola vez, al iniciar**.
- En lote, el costo por reclamo es una fracción del de tiempo real: el pipeline tiene un costo fijo por llamada. Si la predicción puede esperar a la noche, el lote es más barato.
- Esto es solo el modelo. En producción se suman la red, la validación, los registros y la cola de pedidos de un corte masivo (500 por minuto).
"""),
    ("md", """
## 2. Cargar un pickle es ejecutar código

`pickle` y `joblib` guardan casi cualquier objeto de Python. Para reconstruirlo, al cargar el archivo ejecutan las instrucciones que el archivo trae. Armamos un archivo "modelo" con una sorpresa inofensiva adentro.
"""),
    ("code", """
import pickle

class ModeloSospechoso:
    def __reduce__(self):
        # Le dice a pickle cómo reconstruir el objeto: llamando a esta función con estos argumentos
        return (print, ("Este mensaje lo imprimió el archivo al cargarse. Podría haber borrado tus datos.",))

with open("modelo_de_internet.pkl", "wb") as f:
    pickle.dump(ModeloSospechoso(), f)

with open("modelo_de_internet.pkl", "rb") as f:
    objeto = pickle.load(f)          # solo cargamos: no llamamos a ningún método
print("Lo que quedó cargado:", objeto)
"""),
    ("md", """
**Para comentar en clase:**

- Nadie llamó a ningún método: alcanzó con `pickle.load`. En lugar de `print`, el archivo podría haber llamado a `os.system`.
- Regla: **cargar solo modelos que generamos nosotros**, desde un almacenamiento controlado (el registro de MLflow, por ejemplo).
- Si hay que intercambiar modelos con terceros u otros lenguajes, conviene un formato que no ejecuta código, como ONNX o `skops`, verificando que las predicciones coincidan.
"""),
]

GUIA = [
    ("md", """
En este laboratorio servimos el modelo de prioridad de Conecta como una API: guardamos el pipeline entrenado, escribimos el contrato con **Pydantic** y el servicio con **FastAPI**, y lo probamos. En clase lo corremos con `uvicorn` y lo empaquetamos con Docker; en el notebook lo probamos con `TestClient`, que hace pedidos HTTP a la aplicación sin levantar un servidor.

Las celdas que empiezan con `%%writefile` guardan su contenido en un archivo: son los mismos `contrato.py` y `main.py` que después van al contenedor. Corré primero esta celda, que arma los datos de la semana 5.
"""),
    ("code", """
import warnings
import numpy as np
import pandas as pd
warnings.filterwarnings("ignore")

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

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3, "red_degradada": 1}
"""),
    ("ejercicio", {
        "consigna": """
Entrená el pipeline completo (preprocesador + `LogisticRegression(max_iter=1000)`) con todos los datos y guardalo con `joblib.dump` en `modelo.joblib`. Guardá **el pipeline**, no solo el modelo: si el servicio tuviera que imputar y codificar por su cuenta, tarde o temprano lo haría distinto que el entrenamiento.

Después cargalo de nuevo en `cargado` y verificá que predice lo mismo.
""",
        "inicio": """
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                          OneHotEncoder(handle_unknown="ignore")), CAT),
])
modelo = ...
...                                      # guardar en modelo.joblib
cargado = ...
print(cargado.predict_proba(pd.DataFrame([RECLAMO]))[0, 1])
""",
        "solucion": """
import joblib
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                          OneHotEncoder(handle_unknown="ignore")), CAT),
])
modelo = make_pipeline(prep, LogisticRegression(max_iter=1000)).fit(df[NUM + CAT], df["urgente"])
joblib.dump(modelo, "modelo.joblib")
cargado = joblib.load("modelo.joblib")
print(cargado.predict_proba(pd.DataFrame([RECLAMO]))[0, 1])
""",
        "comprobacion": """
import os
assert os.path.exists("modelo.joblib")
assert hasattr(cargado, "named_steps") and "columntransformer" in cargado.named_steps, "guardá el pipeline completo"
assert np.allclose(cargado.predict_proba(df.head(100)), modelo.predict_proba(df.head(100)))
""",
    }),
    ("ejercicio", {
        "consigna": """
Escribí el contrato en `contrato.py`:

- `Reclamo`: `tipo` solo puede ser `corte`, `lentitud` o `factura`; `plan` solo `basico`, `hogar` o `pro`; `zona` es texto; `antiguedad_meses` es un número mayor o igual que 0; `reclamos_previos` es un entero mayor o igual que 0; `red_degradada` es 0 o 1.
- `Prioridad`: `urgente` (booleano) y `probabilidad` (número).

Usá `Literal` para limitar los valores y `Field(ge=..., le=...)` para los rangos. Los nombres tienen que coincidir con las columnas del pipeline.
""",
        "inicio": """
%%writefile contrato.py
from typing import Literal

from pydantic import BaseModel, Field

class Reclamo(BaseModel):
    tipo: Literal["corte", "lentitud", "factura"]
    plan: ...
    zona: str
    antiguedad_meses: ...
    reclamos_previos: ...
    red_degradada: ...

class Prioridad(BaseModel):
    ...
""",
        "solucion": """
%%writefile contrato.py
from typing import Literal

from pydantic import BaseModel, Field

class Reclamo(BaseModel):
    tipo: Literal["corte", "lentitud", "factura"]
    plan: Literal["basico", "hogar", "pro"]
    zona: str
    antiguedad_meses: float = Field(ge=0)
    reclamos_previos: int = Field(ge=0)
    red_degradada: int = Field(ge=0, le=1)

class Prioridad(BaseModel):
    urgente: bool
    probabilidad: float
""",
        "comprobacion": """
import importlib
import contrato
importlib.reload(contrato)
from pydantic import ValidationError

assert contrato.Reclamo(**RECLAMO).model_dump() == {**RECLAMO, "antiguedad_meses": 14.0}
for campo, valor in [("tipo", "otro"), ("plan", "premium"), ("antiguedad_meses", -1),
                     ("reclamos_previos", -2), ("red_degradada", 2)]:
    try:
        contrato.Reclamo(**{**RECLAMO, campo: valor})
        raise AssertionError(f"{campo}={valor!r} tendría que ser inválido")
    except ValidationError:
        pass
assert set(contrato.Prioridad.model_fields) == {"urgente", "probabilidad"}
""",
    }),
    ("ejercicio", {
        "consigna": """
Escribí el servicio en `main.py`, con dos endpoints:

- `GET /health`: devuelve `{"estado": "ok"}`.
- `POST /predict`: recibe un `Reclamo` y devuelve una `Prioridad`. Convertí el reclamo en un `DataFrame` de una fila con `r.model_dump()`, calculá la probabilidad de urgencia con `predict_proba` y marcá como urgente si es mayor o igual que 0,5. Redondeá la probabilidad a 3 decimales.

El modelo se carga **una sola vez**, al importar el módulo, no dentro de la función.
""",
        "inicio": """
%%writefile main.py
import joblib
import pandas as pd
from fastapi import FastAPI
from contrato import Prioridad, Reclamo

app = FastAPI(title="Conecta: prioridad de reclamos")
modelo = joblib.load("modelo.joblib")  # una sola vez, al iniciar

@app.get("/health")
def salud() -> dict:
    ...

@app.post("/predict")
def predecir(r: Reclamo) -> Prioridad:
    p = ...
    return ...
""",
        "solucion": """
%%writefile main.py
import joblib
import pandas as pd
from fastapi import FastAPI
from contrato import Prioridad, Reclamo

app = FastAPI(title="Conecta: prioridad de reclamos")
modelo = joblib.load("modelo.joblib")  # una sola vez, al iniciar

@app.get("/health")
def salud() -> dict:
    return {"estado": "ok"}

@app.post("/predict")
def predecir(r: Reclamo) -> Prioridad:
    p = float(modelo.predict_proba(pd.DataFrame([r.model_dump()]))[0, 1])
    return Prioridad(urgente=p >= 0.5, probabilidad=round(p, 3))
""",
        "comprobacion": """
import main
importlib.reload(main)
from fastapi.testclient import TestClient

cliente = TestClient(main.app)
assert cliente.get("/health").json() == {"estado": "ok"}
r = cliente.post("/predict", json=RECLAMO)
assert r.status_code == 200, r.text
assert set(r.json()) == {"urgente", "probabilidad"}
assert r.json()["urgente"] is True and abs(r.json()["probabilidad"] - 0.934) < 0.005, r.json()
""",
    }),
    ("md", """
## Antes de empaquetar

En la computadora, levantarías el servicio con `uvicorn main:app --reload` y abrirías `http://localhost:8000/docs` para probarlo desde el navegador. Acá hacemos las mismas pruebas con `TestClient`.
"""),
    ("ejercicio", {
        "consigna": """
Probá el servicio con los casos de la tabla de la clase. Para cada caso, guardá en `resultados` el código de estado HTTP que devuelve:

| Caso | Pedido |
| --- | --- |
| `valido` | `POST /predict` con `RECLAMO` |
| `tipo_invalido` | `POST /predict` con `tipo` igual a `"otro"` |
| `falta_campo` | `POST /predict` sin el campo `zona` |
| `salud` | `GET /health` |
| `documentacion` | `GET /docs` |

Después, del error de `tipo_invalido`, sacá en `campo` el nombre del campo inválido: está en `respuesta.json()["detail"][0]["loc"]`.
""",
        "inicio": """
sin_zona = {k: v for k, v in RECLAMO.items() if k != "zona"}
resultados = {
    "valido": cliente.post("/predict", json=RECLAMO).status_code,
    "tipo_invalido": ...,
    "falta_campo": ...,
    "salud": ...,
    "documentacion": ...,
}
error = cliente.post("/predict", json={**RECLAMO, "tipo": "otro"}).json()
campo = ...
print(resultados)
print(campo, "|", error["detail"][0]["msg"])
""",
        "solucion": """
sin_zona = {k: v for k, v in RECLAMO.items() if k != "zona"}
resultados = {
    "valido": cliente.post("/predict", json=RECLAMO).status_code,
    "tipo_invalido": cliente.post("/predict", json={**RECLAMO, "tipo": "otro"}).status_code,
    "falta_campo": cliente.post("/predict", json=sin_zona).status_code,
    "salud": cliente.get("/health").status_code,
    "documentacion": cliente.get("/docs").status_code,
}
error = cliente.post("/predict", json={**RECLAMO, "tipo": "otro"}).json()
campo = error["detail"][0]["loc"][-1]
print(resultados)
print(campo, "|", error["detail"][0]["msg"])
""",
        "comprobacion": """
assert resultados == {"valido": 200, "tipo_invalido": 422, "falta_campo": 422,
                      "salud": 200, "documentacion": 200}
assert campo == "tipo"
""",
    }),
    ("ejercicio", {
        "consigna": """
El requisito de Conecta es **300 ms de latencia p95**. Mandá 200 pedidos válidos a `/predict`, variando el tipo de reclamo y los reclamos previos, medí cuánto tarda cada uno con `time.perf_counter()` y calculá la mediana (`p50`) y el percentil 95 (`p95`) en milisegundos con `np.percentile`.
""",
        "inicio": """
import time

tiempos = []
for i in range(200):
    pedido = {**RECLAMO, "tipo": ["corte", "lentitud", "factura"][i % 3], "reclamos_previos": i % 5}
    ...
p50, p95 = ...
print(f"p50 {p50:.1f} ms | p95 {p95:.1f} ms")
""",
        "solucion": """
import time

tiempos = []
for i in range(200):
    pedido = {**RECLAMO, "tipo": ["corte", "lentitud", "factura"][i % 3], "reclamos_previos": i % 5}
    t0 = time.perf_counter()
    cliente.post("/predict", json=pedido)
    tiempos.append((time.perf_counter() - t0) * 1000)
p50, p95 = np.percentile(tiempos, [50, 95])
print(f"p50 {p50:.1f} ms | p95 {p95:.1f} ms")
""",
        "comprobacion": """
assert len(tiempos) == 200
assert 0 < p50 <= p95 < 300, "el servicio no cumple el requisito de latencia"
""",
    }),
    ("md", """
Este número no incluye la red ni la carga de un corte masivo. Igual sirve como referencia: si ya en la máquina local se pasa de 300 ms, en producción no va a cumplir.
"""),
    ("ejercicio", {
        "consigna": """
La imagen Docker tiene que instalar **las mismas versiones** con las que se entrenó y probó el modelo: si cambia la versión de scikit-learn, el pipeline guardado puede no cargar o predecir distinto. Escribí `requirements.txt` con una línea `paquete==versión` para cada paquete de `PAQUETES`, usando `importlib.metadata.version`.
""",
        "inicio": """
from importlib.metadata import version
from pathlib import Path

PAQUETES = ["fastapi", "uvicorn", "pandas", "scikit-learn", "joblib"]
lineas = ...
Path("requirements.txt").write_text(...)
print(Path("requirements.txt").read_text())
""",
        "solucion": """
from importlib.metadata import version
from pathlib import Path

PAQUETES = ["fastapi", "uvicorn", "pandas", "scikit-learn", "joblib"]
lineas = [f"{p}=={version(p)}" for p in PAQUETES]
Path("requirements.txt").write_text("\\n".join(lineas) + "\\n")
print(Path("requirements.txt").read_text())
""",
        "comprobacion": """
import sklearn
req = Path("requirements.txt").read_text().split()
assert [r.split("==")[0] for r in req] == PAQUETES, "una línea por paquete, en el mismo orden"
assert f"scikit-learn=={sklearn.__version__}" in req
""",
    }),
    ("md", """
## Al contenedor

Ya están los cuatro archivos que necesita la imagen: `main.py`, `contrato.py`, `modelo.joblib` y `requirements.txt`. Copialos a una carpeta del proyecto y agregá este `Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py contrato.py modelo.joblib ./
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Fijate en el orden: las dependencias se instalan **antes** de copiar el código. Docker guarda cada paso como una capa en caché; si solo cambia `main.py`, no vuelve a instalar todo. `0.0.0.0` hace que el servicio acepte conexiones desde fuera del contenedor.

Desde una terminal, en esa carpeta:

```bash
docker build -t conecta-api:1.0 .
docker run -d -p 8000:8000 --name conecta conecta-api:1.0
curl -X POST localhost:8000/predict \\
  -H "Content-Type: application/json" \\
  -d '{"tipo": "corte", "plan": "hogar", "zona": "sur",
       "antiguedad_meses": 14, "reclamos_previos": 3,
       "red_degradada": 1}'
# {"urgente":true,"probabilidad":0.934}
```

Probá también un pedido con un tipo inválido: tiene que volver un 422.
"""),
]
