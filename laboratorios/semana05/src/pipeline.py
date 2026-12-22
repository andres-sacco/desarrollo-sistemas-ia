from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from datos import df

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]

def preprocesador(num=NUM, cat=CAT):
    numericas = make_pipeline(SimpleImputer(strategy="median"),
                              StandardScaler())
    categoricas = make_pipeline(SimpleImputer(strategy="most_frequent"),
                                OneHotEncoder(handle_unknown="ignore"))
    return ColumnTransformer([("num", numericas, num),
                              ("cat", categoricas, cat)])

X, y = df[NUM + CAT], df["urgente"]
modelo = make_pipeline(preprocesador(), LogisticRegression(max_iter=1000))
auc = cross_val_score(modelo, X, y, cv=5, scoring="roc_auc")
print(f"Sin fuga: AUC {auc.mean():.3f} ± {auc.std():.3f}")
