"""Datos y preprocesador de la primera parte del laboratorio, reunidos para reutilizarlos desde experimentos.py."""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from datos import df

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]


def preprocesador(num=NUM, cat=CAT):
    numericas = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    categoricas = make_pipeline(SimpleImputer(strategy="most_frequent"),
                                OneHotEncoder(handle_unknown="ignore"))
    return ColumnTransformer([("num", numericas, num), ("cat", categoricas, cat)])


X, y = df[NUM + CAT], df["urgente"]
