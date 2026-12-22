import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.85],
                           random_state=0)
X_tr, X_va, y_tr, y_va = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=0)
p = LogisticRegression().fit(X_tr, y_tr).predict_proba(X_va)[:, 1]
C_FP, C_FN = 3_000, 12_000           # pesos por error

def costo(umbral):
    pred = p >= umbral
    fp = np.sum(pred & (y_va == 0))
    fn = np.sum(~pred & (y_va == 1))
    return fp * C_FP + fn * C_FN
teorico = C_FP / (C_FP + C_FN)       # 0.20
grilla = np.arange(0.05, 0.96, 0.01)
empirico = grilla[np.argmin([costo(u) for u in grilla])]
print(f"teórico {teorico:.2f} | empírico {empirico:.2f}")
print(f"costo 0.50: {costo(0.5):,} | 0.20: {costo(teorico):,}")
