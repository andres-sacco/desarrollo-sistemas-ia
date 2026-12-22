from sklearn.dummy import DummyClassifier
from sklearn.ensemble import (GradientBoostingClassifier,
                              RandomForestClassifier)
from sklearn.linear_model import LogisticRegression

SEMILLA = 42
CANDIDATOS = {
    "referencia": DummyClassifier(strategy="prior"),
    "logistica": LogisticRegression(max_iter=1000),
    "bosque": RandomForestClassifier(n_estimators=300, max_depth=8,
                                     random_state=SEMILLA),
    "boosting": GradientBoostingClassifier(learning_rate=0.05,
                                           random_state=SEMILLA),
}
