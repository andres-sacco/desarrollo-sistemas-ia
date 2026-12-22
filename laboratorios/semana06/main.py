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

import json, logging, time, uuid
from collections import deque
from fastapi import Request

VERSION = "prioridad-v1"
logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("conecta")
estado = {"pedidos": 0, "errores": 0, "lat": deque(maxlen=1000)}

@app.middleware("http")
async def registrar(request: Request, call_next):
    t0 = time.perf_counter()
    resp = await call_next(request)
    ms = (time.perf_counter() - t0) * 1000
    estado["pedidos"] += 1
    estado["errores"] += int(resp.status_code >= 400)
    estado["lat"].append(ms)
    log.info(json.dumps({"id": str(uuid.uuid4()), "ruta": request.url.path,
                         "estado": resp.status_code, "ms": round(ms, 1),
                         "modelo": VERSION}))
    return resp

@app.get("/metrics")
def metricas() -> dict:
    lat = sorted(estado["lat"]) or [0.0]
    return {"pedidos": estado["pedidos"], "errores": estado["errores"],
            "p95_ms": round(lat[int(0.95 * (len(lat) - 1))], 1)}
