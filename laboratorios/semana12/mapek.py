import numpy as np
from sklearn.metrics import roc_auc_score

K = {"umbral_auc": 0.75, "modelo": None,   # base de conocimiento
     "historial": []}

def ventana(dia, n=1000, seed=0):
    """Reclamos de un día; desde el día 5 la tormenta cambia todo."""
    rng = np.random.default_rng(seed + dia)
    X = rng.normal(size=(n, 4))   # previos, rural, antig., velocidad
    w = [2, 0, -1, 0] if dia < 5 else [0, 2, -1, 1]
    y = (X @ w + rng.normal(size=n) > 0).astype(int)
    return X, y

def monitorear(X, y):                      # M: métricas de la ventana
    p = K["modelo"].predict_proba(X)[:, 1]
    return {"auc": roc_auc_score(y, p), "n": len(y)}

def analizar(m):                           # A: ¿hay que actuar?
    return m["auc"] < K["umbral_auc"]
