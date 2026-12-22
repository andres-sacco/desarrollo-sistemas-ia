import networkx as nx

TRIPLETAS = [
    ("Ana", "vive_en", "Barrio Norte"),
    ("Barrio Norte", "servido_por", "Nodo N12"),
    ("Nodo N12", "tiene_incidente", "INC-4471"),
    ("INC-4471", "es_de_tipo", "corte de fibra"),
    ("P-07", "resuelve", "corte de fibra"),
    ("Luis", "vive_en", "Barrio Sur"),
    ("Barrio Sur", "servido_por", "Nodo S03"),
]
G = nx.DiGraph()
for s, p, o in TRIPLETAS:
    G.add_edge(s, o, rel=p)

def contexto_cliente(cliente, saltos=3):
    """Hechos que salen de nodos a hasta `saltos` aristas del cliente."""
    cerca = nx.single_source_shortest_path_length(G, cliente, saltos)
    return [f"{s} {d['rel']} {o}"
            for s, o, d in G.edges(data=True) if s in cerca]

print(contexto_cliente("Ana"))

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROCEDIMIENTOS = {
    "P-07": "Corte de fibra en un nodo: informar la demora estimada, "
            "no enviar técnico al domicilio y abrir un aviso masivo.",
    "P-12": "Lentitud por wifi: revisar canal y banda, sugerir 5 GHz "
            "y reiniciar el módem.",
    "P-21": "Factura duplicada: validar los pagos y emitir una nota "
            "de crédito.",
}
ids = list(PROCEDIMIENTOS)
vec = TfidfVectorizer()
X = vec.fit_transform(PROCEDIMIENTOS.values())

def recuperar(consulta, k=2):
    sim = cosine_similarity(vec.transform([consulta]), X)[0]
    mejores = sim.argsort()[::-1][:k]
    return [(ids[i], round(float(sim[i]), 2)) for i in mejores]

print(recuperar("cliente sin servicio por un corte de fibra en el nodo"))

import os
import requests
def armar_prompt(pregunta, hechos, procs):
    docs = [f"[{i}] {PROCEDIMIENTOS[i]}" for i, _ in procs]
    return ("Respondé solo con este contexto y citá el procedimiento. "
            "Si no alcanza, decí que no sabés.\n\nContexto:\n"
            + "\n".join(hechos + docs) + f"\n\nPregunta: {pregunta}")

def generar(prompt):
    """Cualquier API compatible con /chat/completions, nube o local."""
    r = requests.post(os.environ["LLM_URL"], timeout=60,
        headers={"Authorization": f"Bearer {os.getenv('LLM_KEY', '')}"},
        json={"model": os.environ["LLM_MODEL"],
              "messages": [{"role": "user", "content": prompt}]})
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

pregunta = "¿Qué le digo a Ana? Reclama porque no tiene servicio."
hechos = contexto_cliente("Ana")
procs = recuperar(pregunta + " " + " ".join(hechos))
prompt = armar_prompt(pregunta, hechos, procs)
print(generar(prompt) if "LLM_URL" in os.environ else prompt)
