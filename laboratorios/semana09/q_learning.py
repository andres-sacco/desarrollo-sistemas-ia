import numpy as np
import gymnasium as gym

env = gym.make("FrozenLake-v1", is_slippery=False)
Q = np.zeros((env.observation_space.n, env.action_space.n))
alfa, gamma, eps = 0.1, 0.95, 0.2
rng = np.random.default_rng(0)

for episodio in range(3000):
    s, _ = env.reset(seed=episodio)
    fin = False
    while not fin:
        if rng.random() < eps:                      # explorar
            a = int(rng.integers(env.action_space.n))
        else:                                       # explotar
            mejores = np.flatnonzero(Q[s] == Q[s].max())
            a = int(rng.choice(mejores))
        s2, r, term, trunc, _ = env.step(a)
        objetivo = r + gamma * Q[s2].max() * (not term)
        Q[s, a] += alfa * (objetivo - Q[s, a])
        s, fin = s2, term or trunc
print(np.argmax(Q, axis=1).reshape(4, 4))  # 0:izq 1:abajo 2:der 3:arriba
