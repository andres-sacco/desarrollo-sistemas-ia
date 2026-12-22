import pandas as pd
from fairlearn.metrics import (MetricFrame, selection_rate,
                               true_positive_rate)

# En el TP: df = pd.read_csv("decisiones.csv")
def bloque(zona, y, p, n):
    return pd.DataFrame({"zona": [zona] * n, "y": y, "p": p})

df = pd.concat([
    bloque("urbana", 1, 1, 240), bloque("urbana", 1, 0, 60),
    bloque("urbana", 0, 1, 60), bloque("urbana", 0, 0, 640),
    bloque("rural", 1, 1, 96), bloque("rural", 1, 0, 64),
    bloque("rural", 0, 1, 24), bloque("rural", 0, 0, 216)])
mf = MetricFrame(
    metrics={"sel": selection_rate, "tpr": true_positive_rate},
    y_true=df["y"], y_pred=df["p"], sensitive_features=df["zona"])
print(mf.by_group)     # sel 0,30 y 0,30; tpr 0,80 y 0,60
print(mf.difference()) # brechas: sel 0,00; tpr 0,20

# Lo mismo a mano con pandas
print(df.groupby("zona")["p"].mean())               # paridad
print(df[df["y"] == 1].groupby("zona")["p"].mean())  # oportunidad
