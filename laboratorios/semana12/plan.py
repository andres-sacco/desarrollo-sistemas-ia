import optuna
from sklearn.ensemble import HistGradientBoostingClassifier as HGB
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score
from mapek import K

def planificar(X, y, n_trials=20):         # P: buscar un candidato
    def objetivo(trial):
        lr = trial.suggest_float("learning_rate", 0.01, 0.3, log=True)
        prof = trial.suggest_int("max_depth", 2, 6)
        m = HGB(learning_rate=lr, max_depth=prof)
        return cross_val_score(m, X, y, cv=3, scoring="roc_auc").mean()
    estudio = optuna.create_study(
        direction="maximize", sampler=optuna.samplers.TPESampler(seed=0))
    estudio.optimize(objetivo, n_trials=n_trials)
    return HGB(**estudio.best_params).fit(X, y)

def ejecutar(cand, X, y, m):               # E: publicar solo si mejora
    auc_c = roc_auc_score(y, cand.predict_proba(X)[:, 1])
    if auc_c > m["auc"]:
        K["modelo"] = cand
    K["historial"].append((m["auc"], auc_c, auc_c > m["auc"]))
