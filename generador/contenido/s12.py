ARCHIVO = "DSIA_S12_Decision_secuencial_humano_en_el_circuito_y_explicabilidad"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Decisión secuencial, humano en el circuito y explicabilidad",
     "notas": "Seguimos con la unidad 5. La clase pasada decidimos reclamo por reclamo, una sola vez. Hoy vemos decisiones que se encadenan en el tiempo, con procesos de Markov y aprendizaje por refuerzo, y cómo elegir entre explorar y explotar. Después volvemos a lo que pide la Entrega 4: cuándo escalar a una persona, cómo registrar cada decisión y cómo explicarla con SHAP."},

    {"tipo": "tarjetas", "titulo": "Agenda de hoy",
     "subtitulo": "Decidir en el tiempo, con supervisión y con explicaciones",
     "tarjetas": [
         {"titulo": "Secuencial", "items": ["MDP y Bellman", "Q-learning"]},
         {"titulo": "Bandits", "items": ["Explorar o explotar", "ε-greedy y UCB"]},
         {"titulo": "Humano", "items": ["Zona gris y escalamiento", "Revisión de casos"]},
         {"titulo": "Auditoría", "items": ["Registro y SHAP", "Riesgo y responsabilidad"]},
     ],
     "nota": "Laboratorio: Q-learning en FrozenLake y explicaciones con SHAP de un modelo de árboles.",
     "imagen": "explorador",
     "notas": "La primera mitad es más conceptual: el marco formal de las decisiones secuenciales y dos algoritmos, Q-learning y bandits. La segunda mitad es muy práctica y va directo al trabajo práctico: definir la zona en la que decide una persona, guardar un registro auditable y explicar cada decisión. En el laboratorio entrenamos un agente chico y explicamos un modelo de prioridad."},

    {"tipo": "cajas", "titulo": "Decisiones encadenadas",
     "subtitulo": "Cuando una acción cambia lo que se puede hacer después",
     "cajas": [
         {"titulo": "Decisión única", "items": ["Cada reclamo se decide una vez", "El umbral por costos alcanza",
                                               "Ej.: bonificar o no un corte"]},
         {"titulo": "Decisión secuencial", "items": ["Cada acción cambia el estado", "Importa el efecto en el futuro",
                                                    "Ej.: diagnosticar antes de enviar técnico"]},
     ],
     "imagen": "salto",
     "notas": "En la clase pasada cada reclamo se decidía una vez y el umbral por costos resolvía el problema. Pero muchas decisiones de Conecta son secuenciales: si primero hacemos un diagnóstico remoto y falla, después enviamos un técnico, y el cliente acumula horas sin servicio. Elegir bien hoy exige considerar lo que puede pasar después. Para eso usamos los procesos de decisión de Markov."},

    {"tipo": "diagrama", "titulo": "Un reclamo como MDP",
     "subtitulo": "Estados, acciones, probabilidades de transición y recompensas",
     "nodos": [
         {"id": "a", "texto": "Abierto", "x": 0.8, "y": 2.0, "w": 1.7, "h": 3.4, "estilo": "celeste"},
         {"id": "d", "texto": "Diagnóstico remoto", "x": 3.8, "y": 2.0, "w": 2.3, "h": 0.9},
         {"id": "v", "texto": "Visita técnica", "x": 3.8, "y": 4.5, "w": 2.3, "h": 0.9},
         {"id": "r", "texto": "Resuelto", "x": 7.5, "y": 2.0, "w": 1.9, "h": 3.4, "estilo": "oscuro"},
         {"id": "b", "texto": "Baja del cliente", "x": 3.8, "y": 6.0, "w": 2.3, "h": 0.8, "estilo": "negro"},
         {"id": "n", "texto": ["Recompensas", "Resuelto: +10", "Diagnóstico: −1", "Visita: −3", "Baja: −50",
                               "Descuento γ = 0,9"],
          "x": 10.0, "y": 2.0, "w": 2.7, "h": 3.4, "estilo": "nota"},
     ],
     "flechas": [["a", "d", "diagnosticar"], ["a", "v", "enviar técnico"], ["d", "r", "éxito 0,6"],
                 ["d", "v", "falla 0,4"], ["v", "r", "éxito 0,9"], ["v", "b", "falla 0,1"]],
     "notas": "Modelamos un reclamo de corte como un MDP chico. Desde Abierto hay dos acciones: diagnosticar en forma remota o enviar un técnico. El diagnóstico resuelve con probabilidad 0,6 y, si falla, pasa a visita. La visita resuelve con 0,9 y, con 0,1, el cliente se da de baja. Las recompensas expresan el negocio: resolver vale 10, cada acción tiene costo y la baja cuesta 50. La propiedad de Markov dice que el futuro depende solo del estado actual, no de cómo llegamos. Los números son del caso ficticio."},

    {"tipo": "letras", "titulo": "Elementos de un MDP",
     "subtitulo": "La quíntupla que define el problema",
     "imagen": "rompecabezas",
     "items": [
         {"letra": "S", "titulo": "Estados", "texto": "Situaciones posibles: abierto, en visita, resuelto"},
         {"letra": "A", "titulo": "Acciones", "texto": "Lo que el agente puede hacer en cada estado"},
         {"letra": "P", "titulo": "Transiciones", "texto": "P(s' | s, a): a dónde lleva cada acción"},
         {"letra": "R", "titulo": "Recompensa", "texto": "R(s, a, s'): lo que se gana o se pierde"},
         {"letra": "π", "titulo": "Política", "texto": "π(s): qué acción tomar en cada estado"},
     ],
     "notas": "Un MDP se define con estados, acciones, probabilidades de transición, recompensas y un factor de descuento gamma entre 0 y 1, que hace valer menos las recompensas lejanas. Lo que buscamos es una política: una regla que dice qué acción tomar en cada estado. La política óptima es la que maximiza la recompensa acumulada esperada. Fíjense que la política no es una predicción: es un plan de acción completo."},

    {"tipo": "filas", "titulo": "Ecuación de Bellman",
     "subtitulo": "El valor de un estado se define a partir del valor de los siguientes",
     "ancho_etiqueta": 2.5,
     "filas": [
         ["Retorno", "G = r₁ + γ·r₂ + γ²·r₃ + …, con 0 ≤ γ < 1"],
         ["Valor de π", "V^π(s): retorno esperado si seguís π desde s"],
         ["Bellman", "V*(s) = max_a Σ_s' P(s' | s, a) · [R(s, a, s') + γ·V*(s')]"],
         ["Valor de acción", "Q*(s, a) = Σ_s' P(s' | s, a) · [R + γ·max_a' Q*(s', a')]"],
         ["Política óptima", "π*(s) = argmax_a Q*(s, a)"],
     ],
     "notas": "La ecuación de Bellman dice que el valor óptimo de un estado es el de la mejor acción: su recompensa inmediata más el valor descontado de donde caigamos. Calculemos el MDP del reclamo. En Visita: Q = −3 + 0,9 · 10 + 0,1 · (−50) = 1. En Diagnóstico: Q = −1 + 0,6 · 10 + 0,4 · 0,9 · 1 = 5,36. Desde Abierto, diagnosticar vale 0,9 · 5,36 = 4,82 y enviar técnico vale 0,9 · 1 = 0,9: la política óptima es diagnosticar primero. Con el modelo P conocido esto se resuelve con iteración de valores; cuando P es desconocido, aparece Q-learning."},

    {"tipo": "pasos", "titulo": "Q-learning",
     "subtitulo": "Aprender Q(s, a) probando, sin conocer las transiciones",
     "pasos": [
         {"titulo": "Observar", "texto": "Estado actual s"},
         {"titulo": "Elegir", "texto": "Acción a con ε-greedy"},
         {"titulo": "Actuar", "texto": "Recibir r y el nuevo estado s'"},
         {"titulo": "Actualizar", "texto": "Q(s,a) += α·[r + γ·max Q(s',·) − Q(s,a)]"},
         {"titulo": "Repetir", "texto": "Muchos episodios, hasta converger"},
     ],
     "nota": "Ejemplo: Q = 0,40; r = 0; γ = 0,9; max Q(s') = 0,60; α = 0,1. Objetivo 0,54, nuevo Q = 0,414.",
     "imagen": "estrategia",
     "alto": 1.5,
     "notas": "Q-learning estima los valores Q directamente de la experiencia, sin conocer P. Después de cada paso compara lo que esperaba, Q(s, a), con un objetivo mejor informado: la recompensa recibida más el valor descontado del mejor movimiento desde el estado nuevo. Mueve la estimación una fracción alfa hacia ese objetivo. En el ejemplo, el objetivo es 0 + 0,9 · 0,6 = 0,54 y Q pasa de 0,40 a 0,414. Es un método fuera de política: aprende la política óptima aunque explore con otra. En la versión tabular converge si se visitan todos los pares estado-acción lo suficiente."},

    {"tipo": "tabla", "titulo": "Bandits: explorar o explotar",
     "subtitulo": "Un solo paso: elegir según el contexto y aprender de la recompensa observada",
     "encabezados": ["Estrategia", "Cómo elige", "Limitación"],
     "filas": [
         ["ε-greedy", "La mejor estimada; con probabilidad ε, una al azar", "Explora igual las acciones malas"],
         ["UCB", "Media + c·√(ln t / n_a): premia lo poco probado", "Supone recompensas estables"],
         ["Thompson", "Muestrea de la distribución posterior de cada acción", "Requiere un modelo bayesiano"],
         ["En Conecta", "Elegir el canal de aviso: SMS, llamada o app", "Solo ve la respuesta del canal usado"],
     ],
     "notas": "Un bandit es un MDP de un solo paso: hay que elegir una acción y solo se observa la recompensa de la elegida. Si siempre explotamos la que parece mejor, nunca aprendemos si otra era superior; si exploramos demasiado, perdemos recompensa. Epsilon-greedy explora al azar una fracción epsilon de las veces. UCB suma a la media un bono que crece con el tiempo y baja con la cantidad de veces que se probó la acción. En el bandit contextual, la elección depende de las características del cliente, como su plan o su historial de respuestas."},

    {"tipo": "diagrama", "titulo": "Humano en el circuito",
     "subtitulo": "El sistema decide en los extremos y una persona en la zona gris",
     "nodos": [
         {"id": "m", "texto": "p(urgente) calibrada", "x": 0.7, "y": 2.0, "w": 2.2, "h": 3.6, "estilo": "celeste"},
         {"id": "va", "texto": "Visita automática", "x": 4.6, "y": 2.0, "w": 2.4, "h": 0.9, "estilo": "oscuro"},
         {"id": "h", "texto": "Revisión humana", "x": 4.6, "y": 3.35, "w": 2.4, "h": 0.9},
         {"id": "ra", "texto": "Diagnóstico remoto automático", "x": 4.6, "y": 4.7, "w": 2.4, "h": 0.9,
          "estilo": "oscuro"},
         {"id": "o", "texto": "Operador decide y etiqueta", "x": 7.8, "y": 3.35, "w": 2.2, "h": 0.9,
          "estilo": "negro"},
         {"id": "e", "texto": "Datos de entrenamiento", "x": 10.6, "y": 3.35, "w": 2.1, "h": 0.9,
          "estilo": "negro"},
     ],
     "flechas": [["m", "va", "p ≥ 0,35"], ["m", "h", "0,10 a 0,35"], ["m", "ra", "p < 0,10"],
                 ["h", "o"], ["o", "e"]],
     "nota": "También escalan por regla: monto alto, tercer reclamo del mes o respuesta del asistente sin fuente.",
     "notas": "Combinamos el umbral por costos con umbrales de confianza. Lejos del umbral de 0,20 el sistema decide solo; cerca, donde un error de calibración cambia la decisión, decide una persona. El ancho de la zona gris se dimensiona con la capacidad del equipo: si llegan 3.000 reclamos por día y el 15 por ciento cae en la zona gris, son 450 casos; a 8 minutos cada uno, 60 horas de trabajo, o sea siete u ocho operadores. Además hay reglas de escalamiento que no dependen del modelo. Cada decisión del operador queda etiquetada y vuelve al entrenamiento."},

    {"tipo": "tarjetas", "titulo": "Revisión de casos",
     "subtitulo": "Supervisar también lo que el sistema decide solo",
     "tarjetas": [
         {"titulo": "Muestreo", "items": ["2 % de las decisiones automáticas", "Estima el error real"]},
         {"titulo": "Desacuerdos", "items": ["Operador contra modelo", "Señal de deriva o de sesgo"]},
         {"titulo": "Retroalimentación", "items": ["Etiquetas al entrenamiento", "Ojo con el sesgo de selección"]},
     ],
     "nota": "Si solo se etiquetan los casos dudosos, el próximo modelo aprende de una muestra sesgada.",
     "imagen": "lupa_datos",
     "notas": "La supervisión no termina en la zona gris. Una muestra aleatoria de las decisiones automáticas, por ejemplo el 2 por ciento, permite estimar el error real del sistema en producción. La tasa de desacuerdo entre operadores y modelo es una alarma temprana de deriva. Y las etiquetas que producen los operadores alimentan el reentrenamiento, pero con cuidado: si solo llegan casos de la zona gris, el modelo nuevo ve una muestra que no representa a todos los reclamos. Otro riesgo es el sesgo de automatización: el operador que siempre acepta lo que sugiere el sistema."},

    {"tipo": "tabla", "titulo": "Registro de cada decisión",
     "subtitulo": "Lo mínimo para reconstruir por qué se decidió algo",
     "encabezados": ["Campo", "Ejemplo en Conecta"],
     "filas": [
         ["Identificación", "Reclamo 48213 · 3 de noviembre, 14:22"],
         ["Versiones", "Modelo de prioridad v7 · reglas v12 · umbral 0,20"],
         ["Entrada", "horas_corte 12,1 · reclamos_90d 2 · velocidad_pct 82"],
         ["Salida", "p = 0,76 · regla R4 · visita prioritaria"],
         ["Explicación", "SHAP: horas_corte +1,66 · reclamos_90d +0,72 · velocidad_pct −0,63"],
         ["Supervisión", "Automática · no entró en la muestra de revisión"],
     ],
     "notas": "El registro de decisiones es la base de la auditoría. Con él podemos responder qué se decidió, con qué datos, con qué versión del modelo y de las reglas, y por qué. Sin las versiones no se puede reproducir una decisión vieja: el modelo de hoy no es el de hace tres meses. Guarden el registro en un almacenamiento que no se pueda editar y respeten la Ley 25.326: solo los datos personales necesarios, con plazos de conservación definidos."},

    {"tipo": "cajas", "titulo": "SHAP",
     "subtitulo": "Explicar una predicción repartiéndola entre las variables",
     "lado": "der",
     "cajas": [
         {"titulo": "Valores de Shapley", "items": ["Vienen de la teoría de juegos", "Reparten la predicción entre variables",
                                                   "f(x) = E[f(X)] + Σ φᵢ"]},
         {"titulo": "En la práctica", "items": ["TreeExplainer: exacto y rápido en árboles", "En boosting, aportes en log-odds",
                                               "Explican el modelo, no la causa"]},
     ],
     "imagen": "busqueda",
     "notas": "Los valores de Shapley vienen de la teoría de juegos cooperativos: reparten la ganancia de una coalición entre los jugadores según su aporte promedio en todas las coaliciones posibles. SHAP trata a las variables como jugadores y a la predicción como la ganancia. La propiedad clave es la aditividad: el valor base, que es la predicción promedio, más la suma de los aportes da exactamente la predicción del caso. TreeExplainer calcula estos valores en forma exacta y eficiente para modelos de árboles. Ojo: SHAP explica qué usó el modelo, no qué causa la urgencia en el mundo real."},

    {"tipo": "grafico", "titulo": "Explicar un reclamo",
     "subtitulo": "Cómo se arma la predicción del reclamo 74 del laboratorio, en log-odds",
     "tipo_grafico": "linea",
     "categorias": ["Base", "+ horas_corte", "+ reclamos_90d", "+ velocidad_pct", "+ antigüedad"],
     "series": {"Log-odds acumulado": [-0.57, 1.09, 1.81, 1.18, 1.16]},
     "eje_y": "Log-odds de urgencia",
     "y_min": -1, "y_max": 2,
     "comentario": ["Base: −0,57, o sea p ≈ 0,36", "horas_corte = 12,1: +1,66", "reclamos_90d = 2: +0,72",
                    "velocidad_pct = 82: −0,63", "Final: 1,16, o sea p = 0,76"],
     "notas": "Este es el reclamo 74 del laboratorio, el mismo que muestra el gráfico waterfall de SHAP. La línea recorre la suma paso a paso. El modelo parte del valor base, −0,57 en log-odds, que equivale a una probabilidad de 0,36. Las 12 horas de corte suman 1,66 y los dos reclamos previos suman 0,72; la velocidad medida del 82 por ciento resta 0,63, porque indica que el servicio funciona. El resultado es 1,16 en log-odds, una probabilidad de 0,76: supera el umbral y va a visita prioritaria. Esto es lo que se guarda en el registro y lo que se le puede mostrar al operador."},

    {"tipo": "tarjetas", "titulo": "Responsabilidad y riesgo",
     "subtitulo": "Automatizar no transfiere la responsabilidad al modelo",
     "tarjetas": [
         {"titulo": "Dueño", "items": ["Una persona responde", "Nunca «lo decidió el modelo»"]},
         {"titulo": "Límites", "items": ["Tope diario de bonificaciones", "Interruptor a modo manual"]},
         {"titulo": "Riesgos", "items": ["Probabilidad por impacto", "Revisión periódica"]},
         {"titulo": "Marco", "items": ["AI Act como referencia", "Ley 25.326 de datos"]},
     ],
     "nota": "Un sistema automatizado necesita un responsable con nombre y apellido.",
     "imagen": "manos",
     "notas": "Cada decisión automatizada tiene un dueño en la organización que responde por ella. Se fijan límites duros, como un tope diario de bonificaciones automáticas, y un interruptor para volver al modo manual si algo falla. Los riesgos se listan en una matriz de probabilidad e impacto y se revisan periódicamente. Como marco usamos el AI Act europeo, que clasifica los sistemas por nivel de riesgo, y la Ley 25.326 para los datos personales."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Agente de refuerzo simple y explicaciones con SHAP",
     "notas": "Pasamos a la parte práctica: un agente que aprende con Q-learning y un modelo que explica sus decisiones."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Aprender una política y explicar una predicción",
     "imagen": "computadora",
     "objetivo": "Entrenar un agente con Q-learning y explicar con SHAP las predicciones de un modelo de árboles.",
     "pasos": ["Crear FrozenLake 4x4 sin resbalar", "Implementar Q-learning con ε-greedy",
               "Leer la política aprendida", "Entrenar un boosting con reclamos sintéticos",
               "Explicar un reclamo y el conjunto con SHAP"],
     "herramientas": ["Gymnasium", "NumPy", "scikit-learn", "SHAP"],
     "notas": "Instalen gymnasium, shap y matplotlib en el entorno virtual. FrozenLake es una grilla de 4 por 4: el agente sale de la esquina superior izquierda y tiene que llegar a la meta sin caer en los agujeros. Usamos la versión sin resbalar para que las transiciones sean deterministas y el aprendizaje sea rápido. Después pasamos a un modelo de prioridad con datos sintéticos de Conecta y lo explicamos con SHAP. El código completo está en la carpeta laboratorios/semana09 de la cátedra. Si el tiempo no alcanza, hagan primero SHAP, que pide la Entrega 4, y dejen FrozenLake de tarea."},

    {"tipo": "codigo", "titulo": "Q-learning en FrozenLake",
     "subtitulo": "Tabla Q de 16 estados por 4 acciones",
     "archivo": "q_learning.py",
     "codigo": """import numpy as np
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
print(np.argmax(Q, axis=1).reshape(4, 4))  # 0:izq 1:abajo 2:der 3:arriba""",
     "explicacion": ["ε = 0,2: explora un 20 %", "Empates al azar al explotar", "Sin futuro en estados finales",
                     "Política: acción de mayor Q", "Llega a la meta en 6 pasos"],
     "notas": "La tabla Q empieza en cero. En cada paso el agente explora con probabilidad epsilon o explota la mejor acción, rompiendo empates al azar: si no, con todos los Q en cero siempre elegiría la acción 0 y tardaría mucho en encontrar la meta. El término (not term) anula el futuro cuando el episodio terminó en la meta o en un agujero. Al final imprimimos la política: la acción de mayor Q en cada casilla. Con gamma 0,95, el valor de la salida converge a 0,95 a la quinta, unos 0,77, porque la meta está a seis pasos. Prueben con is_slippery=True y comparen."},

    {"tipo": "codigo", "titulo": "Explicar con SHAP",
     "subtitulo": "Modelo de prioridad con datos sintéticos de Conecta",
     "archivo": "explicar.py",
     "codigo": """import numpy as np, pandas as pd, shap
from sklearn.ensemble import GradientBoostingClassifier

rng = np.random.default_rng(0)
n = 3000
X = pd.DataFrame({"horas_corte": rng.exponential(6, n),
                  "reclamos_90d": rng.poisson(1, n),
                  "velocidad_pct": rng.uniform(10, 100, n),
                  "antiguedad_meses": rng.integers(1, 120, n)})
logit = (0.25 * X.horas_corte + 0.6 * X.reclamos_90d
         - 0.03 * X.velocidad_pct - 1.0)
y = rng.random(n) < 1 / (1 + np.exp(-logit))

modelo = GradientBoostingClassifier(random_state=0).fit(X, y)
explicador = shap.TreeExplainer(modelo)
sv = explicador(X.iloc[:500])           # valores en log-odds
i = 74                                  # el reclamo a explicar
shap.plots.waterfall(sv[i])             # un reclamo
shap.plots.beeswarm(sv)                 # todo el conjunto
top = np.argsort(-np.abs(sv.values[i]))[:3]
print({X.columns[j]: round(float(sv.values[i, j]), 2) for j in top})""",
     "explicacion": ["Urgencia sintética conocida", "Boosting: aportes en log-odds", "waterfall: un reclamo",
                     "beeswarm: todo el conjunto", "Los 3 mayores aportes van al registro"],
     "notas": "Generamos reclamos con una regla de urgencia conocida: más horas de corte y más reclamos previos suben la urgencia, y más velocidad medida la baja. Así podemos comprobar que SHAP recupera esa relación. El explicador devuelve un objeto Explanation con valores, valor base y datos. El gráfico waterfall muestra cómo se arma la predicción del reclamo 74 y el beeswarm muestra, para todo el conjunto, qué variables pesan más y en qué dirección. La última línea arma el resumen que guardamos en el registro de decisiones. La antigüedad no entra en la regla y SHAP le asigna aportes casi nulos."},

    {"tipo": "tarjetas", "titulo": "Hacia la Entrega 4",
     "subtitulo": "Decisión y evaluación, semana 12",
     "tarjetas": [
         {"titulo": "Decisión", "items": ["Umbral por matriz de costos", "Reglas en tabla versionada"]},
         {"titulo": "Humano", "items": ["Zona gris con escalamiento", "Muestreo para revisión"]},
         {"titulo": "Registro", "items": ["Cada decisión con versiones", "Mayores aportes SHAP"]},
         {"titulo": "Evaluación", "items": ["Validación y calibración", "Plan de prueba A/B"]},
     ],
     "nota": "Todo se monta sobre el servicio de la Entrega 3: el motor de decisión es un endpoint más.",
     "imagen": "equipo_bandera",
     "notas": "La Entrega 4 pide el motor de decisión automatizada con umbrales según la matriz de costos, escalamiento a una persona y el registro de cada decisión con su explicación SHAP. También pide la evaluación completa, que vemos la clase que viene y la siguiente: validación, calibración, equidad y un plan de prueba A/B. Empiecen ya por la matriz de costos de su dominio: es lo que más discusión lleva."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Q = 0,5; r = 1; γ = 0,9; max Q(s') = 0,5; α = 0,1. ¿Cuánto vale el nuevo Q(s, a)?",
     "imagen": "pensando",
     "opciones": ["1,45", "0,595", "0,545", "0,950"],
     "correcta": 1,
     "notas": "El objetivo es r + γ · max Q(s') = 1 + 0,9 · 0,5 = 1,45. La diferencia con el Q actual es 1,45 − 0,5 = 0,95, y el nuevo Q es 0,5 + 0,1 · 0,95 = 0,595. El 1,45 es el objetivo, no el nuevo valor: Q se mueve solo una fracción alfa hacia él. El 0,95 es la diferencia temporal y el 0,545 sale de olvidar la recompensa inmediata."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "¿Qué garantiza la propiedad de aditividad de los valores SHAP?",
     "imagen": "verdadero_falso",
     "opciones": ["Que la variable de mayor aporte causa el resultado", "Que las variables son independientes",
                  "Que el modelo está bien calibrado", "Que la base más los aportes da la predicción"],
     "correcta": 3,
     "notas": "La aditividad, o eficiencia, asegura que el valor base más la suma de los aportes es exactamente la salida del modelo para ese caso, en la escala en que se explica, como los log-odds. No dice nada sobre causalidad: SHAP describe el modelo, no el mundo. Tampoco garantiza independencia entre variables; de hecho, con variables correlacionadas las explicaciones hay que leerlas con cuidado. Y la calibración es una propiedad de las probabilidades, no de la explicación."},

    {"tipo": "cierre", "detalle": "Métricas de clasificación, regresión y ranking; validación y experimentos",
     "notas": "La próxima clase empezamos la unidad 6, evaluación de desempeño. Vamos a ver qué métrica usar según el problema, cómo diseñar experimentos que sostengan una conclusión y cómo calibrar las probabilidades que hoy dimos por buenas. Traigan también el modelo de su trabajo práctico con sus predicciones de validación. Hoy publicamos el cuestionario de práctica de la unidad 5, sin nota: resuélvanlo en 30 minutos, como si fuera el parcial 2."},
]
