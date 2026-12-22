import numpy as np
from sklearn.calibration import (CalibratedClassifierCV,
                                 CalibrationDisplay, calibration_curve)
from sklearn.metrics import brier_score_loss
from sklearn.naive_bayes import GaussianNB

# Sigue del bloque anterior: X_tr, X_te, y_tr, y_te
p_nb = GaussianNB().fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
cal = CalibratedClassifierCV(GaussianNB(), method="isotonic", cv=5)
p_cal = cal.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]

for nombre, q in [("naive Bayes", p_nb), ("isotónica", p_cal)]:
    real, pred = calibration_curve(y_te, q, n_bins=10,
                                   strategy="uniform")
    print(nombre, f"Brier {brier_score_loss(y_te, q):.4f}")
    print("  predicho", np.round(pred, 2))
    print("  real    ", np.round(real, 2))

CalibrationDisplay.from_predictions(y_te, p_nb, n_bins=10,
                                    strategy="uniform")
