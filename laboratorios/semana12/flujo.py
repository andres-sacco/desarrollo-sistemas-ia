import random

def reclamos(n=10_000, cambio=5_000, seed=42):
    """Flujo de reclamos de Conecta; en t = cambio llega la tormenta."""
    rng = random.Random(seed)
    for t in range(n):
        x = {"previos": rng.randint(0, 5),
             "rural": int(rng.random() < 0.3),
             "fibra": int(rng.random() < 0.4),
             "antig": rng.randint(1, 120)}
        if t < cambio:   # antes: urgente si reclamó muchas veces
            p = 0.9 if x["previos"] >= 3 else 0.1
        else:            # después: urgente si es rural
            p = 0.9 if x["rural"] else 0.1
        yield x, int(rng.random() < p)
