import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import (StratifiedKFold, TimeSeriesSplit,
                                     cross_val_score)

# Sigue de los bloques anteriores: X, y, y_te y p (bosque)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
ap = cross_val_score(LogisticRegression(max_iter=1000), X, y,
                     cv=skf, scoring="average_precision")
print(f"AP por pliegue {np.round(ap, 3)}, media {ap.mean():.3f}")

tss = TimeSeriesSplit(n_splits=4)      # X ordenado por fecha
for tr, te in tss.split(X):
    print("entrena 0 a", tr.max(), "| prueba", te.min(), "a", te.max())

rng = np.random.default_rng(0)         # bootstrap sobre la prueba
aps = []
for _ in range(1000):
    i = rng.integers(0, len(y_te), len(y_te))
    aps.append(average_precision_score(y_te[i], p[i]))
print("IC 95 %:", np.percentile(aps, [2.5, 97.5]).round(3))
