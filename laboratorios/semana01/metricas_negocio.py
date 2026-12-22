import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "cliente": rng.integers(1, 2000, n),
    "fecha": pd.Timestamp("2026-03-01")
             + pd.to_timedelta(rng.integers(0, 30 * 24, n), unit="h"),
    "horas_resolucion": rng.gamma(2.0, 12.0, n),
})
df = df.sort_values(["cliente", "fecha"])

# Repetido: el mismo cliente vuelve a reclamar dentro de 7 días
siguiente = df.groupby("cliente")["fecha"].shift(-1)
df["repetido"] = (siguiente - df["fecha"]) <= pd.Timedelta(days=7)

print("Resolución media (h):", round(df["horas_resolucion"].mean(), 1))
print("Resolución p90 (h):",
      round(df["horas_resolucion"].quantile(0.9), 1))
print(f"Reclamos repetidos a 7 días: {df['repetido'].mean():.1%}")
