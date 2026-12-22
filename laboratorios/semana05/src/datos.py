import numpy as np
import pandas as pd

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

# Faltantes, como en los datos reales
df.loc[rng.random(n) < 0.10, "antiguedad_meses"] = np.nan
df.loc[rng.random(n) < 0.05, "zona"] = np.nan
