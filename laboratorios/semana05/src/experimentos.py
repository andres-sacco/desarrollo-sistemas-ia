import mlflow
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from candidatos import CANDIDATOS, SEMILLA
from conecta import X, preprocesador, y

mlflow.set_experiment("conecta-prioridad")
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

for nombre, clf in CANDIDATOS.items():
    with mlflow.start_run(run_name=nombre):
        modelo = make_pipeline(preprocesador(), clf)
        auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
        mlflow.log_param("modelo", nombre)
        mlflow.log_params(clf.get_params())
        mlflow.log_metric("auc_media", auc.mean())
        mlflow.log_metric("auc_desvio", auc.std())
        modelo.fit(X, y)
        mlflow.sklearn.log_model(modelo, name="modelo",
                                 serialization_format="cloudpickle",
                                 input_example=X.head(3))
        print(f"{nombre:13s} AUC {auc.mean():.3f} ± {auc.std():.3f}")
