import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from pipeline import CAT, NUM, X, df, preprocesador, y
# Fuga 1: preprocesar TODO el conjunto antes de validar
X_todo = preprocesador().fit_transform(X)  # ve los folds de prueba
auc1 = cross_val_score(LogisticRegression(max_iter=1000), X_todo, y,
                       cv=5, scoring="roc_auc")
print(f"Preprocesado afuera: AUC {auc1.mean():.3f}")

# Fuga 2: una variable que se conoce DESPUÉS de atender el reclamo
rng = np.random.default_rng(0)
df["horas_resolucion"] = np.where(df["urgente"] == 1,
                                  rng.gamma(2, 3, len(df)),
                                  rng.gamma(2, 12, len(df)))
num2 = NUM + ["horas_resolucion"]
modelo2 = make_pipeline(preprocesador(num2),
                        LogisticRegression(max_iter=1000))
auc2 = cross_val_score(modelo2, df[num2 + CAT], y, cv=5,
                       scoring="roc_auc")
print(f"Con horas_resolucion: AUC {auc2.mean():.3f}")
