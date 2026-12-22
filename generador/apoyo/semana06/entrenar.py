"""Entrena el modelo de prioridad de Conecta y lo guarda en modelo.joblib para la API.

Usa los mismos datos sintéticos y el mismo preprocesador de las clases 6 y 7.
Uso: python entrenar.py
"""
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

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
prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
    ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                          OneHotEncoder(handle_unknown="ignore")), CAT),
])
modelo = make_pipeline(prep, LogisticRegression(max_iter=1000)).fit(df[NUM + CAT], df["urgente"])
joblib.dump(modelo, "modelo.joblib")
print("modelo.joblib guardado")
