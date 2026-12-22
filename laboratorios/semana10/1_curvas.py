from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (PrecisionRecallDisplay, RocCurveDisplay,
                             average_precision_score, roc_auc_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.92],
                           class_sep=0.8, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=0)
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=5,
                            random_state=0, n_jobs=-1)
p = rf.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]

RocCurveDisplay.from_predictions(y_te, p, plot_chance_level=True)
PrecisionRecallDisplay.from_predictions(y_te, p,
                                        plot_chance_level=True)
print(f"ROC-AUC {roc_auc_score(y_te, p):.3f}")
print(f"PR-AUC (AP) {average_precision_score(y_te, p):.3f}")
print(f"prevalencia {y_te.mean():.3f}")   # PR-AUC del azar
