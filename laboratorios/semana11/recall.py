from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

procs = {"P1": "corte total del servicio: revisar el nodo de la zona",
         "P2": "internet lento: medir velocidad y reiniciar el módem",
         "P3": "factura con cargo duplicado: bonificar el importe",
         "P4": "fibra sin señal: revisar la potencia de la ONT",
         "P5": "tormenta: priorizar los cortes masivos por zona"}
ids, vec = list(procs), TfidfVectorizer().fit(procs.values())
M = vec.transform(procs.values())

def buscar(pregunta, k):
    sim = cosine_similarity(vec.transform([pregunta]), M)[0]
    return [ids[i] for i in sim.argsort()[::-1][:k]]

evalset = [  # pregunta, relevantes, respuesta de referencia
    ("Me cobraron dos veces la factura", {"P3"}, "Bonificar el cargo"),
    ("Desde la tormenta no tengo servicio", {"P5", "P1"}, "Revisar nodo"),
    ("La fibra nueva no tiene señal", {"P4"}, "Revisar la ONT")]
for k in (1, 3):
    r = [len(set(buscar(q, k)) & rel) / len(rel) for q, rel, _ in evalset]
    print(f"recall@{k} = {sum(r) / len(r):.2f}")   # 0.50 y 1.00
