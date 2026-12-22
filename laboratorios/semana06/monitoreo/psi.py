import numpy as np
from scipy.stats import ks_2samp

def psi(ref, act, bins=10):
    """Population Stability Index con cortes en los deciles de ref."""
    cortes = np.quantile(ref, np.linspace(0, 1, bins + 1))
    cortes[0], cortes[-1] = -np.inf, np.inf
    r = np.histogram(ref, cortes)[0] / len(ref)
    a = np.histogram(act, cortes)[0] / len(act)
    r, a = np.clip(r, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - r) * np.log(a / r)))

rng = np.random.default_rng(7)
ref = rng.gamma(2, 20, 5000)  # antigüedad al entrenar (meses)
hoy = rng.gamma(2, 14, 1000)  # esta semana: más clientes nuevos
valor = psi(ref, hoy)
ks = ks_2samp(ref, hoy)
print(f"PSI {valor:.3f} | KS {ks.statistic:.3f} | p {ks.pvalue:.1e}")
if valor > 0.25:
    print("ALERTA: deriva grande en antiguedad_meses")
print(f"Control sin deriva: PSI {psi(ref, rng.gamma(2, 20, 1000)):.3f}")
