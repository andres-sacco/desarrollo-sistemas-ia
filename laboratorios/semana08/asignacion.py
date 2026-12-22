import numpy as np
from scipy.optimize import linprog

tecnicos = ["Ana", "Beto", "Caro"]
visitas = ["V1", "V2", "V3", "V4", "V5"]
minutos = np.array([[20, 35, 50, 15, 40],    # Ana
                    [30, 10, 25, 45, 20],    # Beto
                    [45, 30, 15, 35, 25]])   # Caro
T, V = minutos.shape
CAPACIDAD = 2                                # visitas por turno

# x aplanado: x[i*V + j] = 1 si el técnico i hace la visita j
A_eq = np.kron(np.ones(T), np.eye(V))        # cada visita, un técnico
A_ub = np.kron(np.eye(T), np.ones(V))        # tope por técnico
res = linprog(minutos.ravel(), A_ub=A_ub, b_ub=[CAPACIDAD] * T,
              A_eq=A_eq, b_eq=np.ones(V), bounds=(0, 1),
              method="highs")

x = res.x.reshape(T, V).round().astype(int)
for i, nombre in enumerate(tecnicos):
    print(nombre, [visitas[j] for j in np.flatnonzero(x[i])])
print("minutos totales:", res.fun)
