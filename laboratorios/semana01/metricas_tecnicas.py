import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score

rng = np.random.default_rng(0)
n = 1000
y = (rng.random(n) < 0.05).astype(int)       # 1 = crítico (~5 %)

# Línea base: nunca predice "crítico"
base = np.zeros(n, dtype=int)
# Regla simple: detecta 80 % de los críticos, marca 8 % de los demás
regla = np.where(y == 1, rng.random(n) < 0.80, rng.random(n) < 0.08)
regla = regla.astype(int)

for nombre, pred in [("Base", base), ("Regla", regla)]:
    acc = accuracy_score(y, pred)
    rec = recall_score(y, pred, zero_division=0)
    pre = precision_score(y, pred, zero_division=0)
    print(f"{nombre:6} accuracy={acc:.2f}  recall={rec:.2f}  "
          f"precision={pre:.2f}")
