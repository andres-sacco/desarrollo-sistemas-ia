from river import drift, metrics, tree, utils
from flujo import reclamos

modelo = tree.HoeffdingTreeClassifier(grace_period=100)
detector = drift.ADWIN(delta=0.002)
acc = utils.Rolling(metrics.Accuracy, window_size=500)

for t, (x, y) in enumerate(reclamos()):
    y_pred = modelo.predict_one(x)        # 1) predecir
    if y_pred is not None:
        acc.update(y, y_pred)
        detector.update(int(y_pred != y))  # error 0 o 1
        if detector.drift_detected:
            print(f"t={t}: deriva, acc={acc.get():.2f}")
            modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    modelo.learn_one(x, y)                # 2) recién ahí aprender
    if t % 500 == 499:
        print(f"t={t + 1}: acc últimos 500 = {acc.get():.2f}")
