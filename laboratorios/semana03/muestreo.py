import numpy as np

rng = np.random.default_rng(7)

def muestrear(n):
    """Genera n escenarios siguiendo la red, de padres a hijos."""
    lluvia = rng.random(n) < 0.20
    falla = rng.random(n) < np.where(lluvia, 0.10, 0.02)
    corte = rng.random(n) < np.where(falla, 0.90, 0.05)
    return lluvia, falla, corte

for n in [100, 300, 1_000, 3_000, 10_000, 30_000, 100_000]:
    lluvia, falla, corte = muestrear(n)
    # Muestreo por rechazo: descartamos las muestras sin corte
    estimado = falla[corte].mean()
    print(f"n={n:>7,}  aceptadas={corte.sum():>6,}  "
          f"P(Falla | Corte) ≈ {estimado:.3f}")

# n=100,000  aceptadas= 8,151  P(Falla | Corte) ≈ 0.404
