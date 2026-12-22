import numpy as np, pandas as pd, shap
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
explicador = shap.TreeExplainer(modelo)
sv = explicador(X.iloc[:500])           # valores en log-odds
i = 74                                  # el reclamo a explicar
shap.plots.waterfall(sv[i])             # un reclamo
shap.plots.beeswarm(sv)                 # todo el conjunto
top = np.argsort(-np.abs(sv.values[i]))[:3]
print({X.columns[j]: round(float(sv.values[i, j]), 2) for j in top})
