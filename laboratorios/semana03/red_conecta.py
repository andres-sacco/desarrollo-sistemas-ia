from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

red = DiscreteBayesianNetwork([("Lluvia", "Falla"), ("Falla", "Corte")])
E = ["no", "si"]                    # estados de las tres variables

cpd_l = TabularCPD("Lluvia", 2, [[0.8], [0.2]],
                   state_names={"Lluvia": E})
cpd_f = TabularCPD("Falla", 2,
                   [[0.98, 0.90],    # Falla=no | Lluvia=no, Lluvia=si
                    [0.02, 0.10]],   # Falla=si | Lluvia=no, Lluvia=si
                   evidence=["Lluvia"], evidence_card=[2],
                   state_names={"Falla": E, "Lluvia": E})
cpd_c = TabularCPD("Corte", 2,
                   [[0.95, 0.10],    # Corte=no | Falla=no, Falla=si
                    [0.05, 0.90]],   # Corte=si | Falla=no, Falla=si
                   evidence=["Falla"], evidence_card=[2],
                   state_names={"Corte": E, "Falla": E})

red.add_cpds(cpd_l, cpd_f, cpd_c)
print(red.check_model())            # True si las tablas son válidas

from pgmpy.inference import VariableElimination

inf = VariableElimination(red)
consultas = [
    ("Falla", {"Corte": "si"}),
    ("Falla", {"Corte": "si", "Lluvia": "si"}),
    ("Lluvia", {"Corte": "si"}),
]
for var, ev in consultas:
    q = inf.query([var], evidence=ev, show_progress=False)
    p = q.get_value(**{var: "si"})
    print(f"P({var}=si | {ev}) = {p:.3f}")

# P(Falla=si | {'Corte': 'si'}) = 0.402
# P(Falla=si | {'Corte': 'si', 'Lluvia': 'si'}) = 0.667
# P(Lluvia=si | {'Corte': 'si'}) = 0.335
