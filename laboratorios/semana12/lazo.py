import optuna
from sklearn.linear_model import LogisticRegression
from mapek import K, ventana, monitorear, analizar
from plan import planificar, ejecutar
optuna.logging.set_verbosity(optuna.logging.WARNING)

K["modelo"] = LogisticRegression().fit(*ventana(0))
for dia in range(1, 10):
    X, y = ventana(dia)
    m = monitorear(X, y)
    accion = "mantener"
    if analizar(m):
        cand = planificar(X[:700], y[:700])     # entrena con el 70 %
        ejecutar(cand, X[700:], y[700:], monitorear(X[700:], y[700:]))
        accion = "reentrenar"
    print(dia, round(m["auc"], 3), accion)
print(K["historial"])
