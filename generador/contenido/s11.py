ARCHIVO = "DSIA_S11_Soporte_a_la_decision_reglas_y_optimizacion"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Soporte a la decisión, reglas y optimización",
     "notas": "Empezamos la unidad 5. Hasta ahora el sistema de Conecta predecía: ahora tiene que decidir. Vemos cuánta autonomía darle, cómo escribir las reglas en una tabla de decisión, cómo fijar el umbral del modelo según lo que cuesta cada error y cómo asignar técnicos con programación lineal. Hoy también se entrega la Entrega 3 del trabajo práctico."},

    {"tipo": "tarjetas", "titulo": "Objetivos de la clase",
     "subtitulo": "Pasar de una predicción a una decisión con fundamento",
     "tarjetas": [
         {"titulo": "Autonomía", "items": ["Soporte o automatización", "Criterios para elegir"]},
         {"titulo": "Reglas", "items": ["Tablas de decisión", "Orden y cobertura"]},
         {"titulo": "Costos", "items": ["Matriz de costos", "Umbral óptimo"]},
         {"titulo": "Optimización", "items": ["Programación lineal", "Heurísticas de ruteo"]},
     ],
     "nota": "Laboratorio: el motor de decisión de Conecta con reglas, umbral y asignación de técnicos.",
     "imagen": "estrategia",
     "notas": "Una predicción sola no cambia nada: alguien tiene que actuar. Hoy armamos la capa que convierte la probabilidad de urgencia en una acción concreta. Primero decidimos cuánta autonomía darle al sistema, después escribimos las reglas, fijamos el umbral con los costos del negocio y cerramos con un problema de asignación de técnicos."},

    {"tipo": "tabla", "titulo": "Soporte o automatización",
     "subtitulo": "Dos formas de usar el mismo modelo",
     "encabezados": ["Aspecto", "Soporte a la decisión", "Decisión automatizada"],
     "filas": [
         ["Quién decide", "Una persona, con la ayuda del sistema", "El sistema, dentro de límites fijados"],
         ["Volumen", "Decenas o cientos de casos por día", "Miles de casos por día"],
         ["Latencia", "Minutos u horas", "Milisegundos o segundos"],
         ["Riesgo típico", "Aceptar la sugerencia sin mirarla", "Un error sistemático repetido a escala"],
         ["En Conecta", "Sugerir el procedimiento al operador", "Otorgar la bonificación por corte"],
     ],
     "notas": "En el soporte a la decisión el sistema recomienda y una persona decide; en la decisión automatizada el sistema ejecuta la acción. No es una elección del modelo sino del diseño. El riesgo del soporte es el sesgo de automatización: el operador acepta la sugerencia sin revisarla. El riesgo de automatizar es que un error se repite miles de veces antes de que alguien lo note. En Conecta conviven las dos: el asistente sugiere procedimientos, y la bonificación por corte se otorga sola."},

    {"tipo": "letras", "titulo": "Niveles de autonomía",
     "subtitulo": "De menor a mayor delegación en el sistema",
     "imagen": "caminos",
     "items": [
         {"letra": "1", "titulo": "Informa", "texto": "Muestra datos y la predicción; decide la persona"},
         {"letra": "2", "titulo": "Recomienda", "texto": "Sugiere una acción y la persona la confirma"},
         {"letra": "3", "titulo": "Actúa con veto", "texto": "Ejecuta, y una persona puede revertir a tiempo"},
         {"letra": "4", "titulo": "Autónomo", "texto": "Ejecuta solo y se audita después"},
     ],
     "notas": "Pensar en niveles evita la discusión de todo o nada. En el nivel 1 el sistema solo informa, por ejemplo un tablero con la probabilidad de urgencia. En el 2 recomienda y el operador confirma con un clic. En el 3 ejecuta, pero hay una ventana para revertir: la visita queda agendada y un supervisor puede cancelarla en la próxima hora. En el 4 decide solo y se revisa una muestra después. Un mismo sistema puede tener acciones en niveles distintos."},

    {"tipo": "cajas", "titulo": "Cómo elegir el nivel",
     "subtitulo": "El costo del error manda, no la exactitud del modelo",
     "cajas": [
         {"titulo": "Más autonomía si", "items": ["El error es barato y reversible", "Hay mucho volumen y poca latencia",
                                                 "El modelo está calibrado y estable"]},
         {"titulo": "Menos autonomía si", "items": ["El error es caro o irreversible", "Afecta derechos del cliente",
                                                   "Hay pocos datos o mucha deriva"]},
     ],
     "nota": "En Conecta: una bonificación chica es automática; dar de baja un servicio, siempre una persona.",
     "imagen": "seguridad",
     "notas": "El criterio principal es cuánto cuesta equivocarse y si se puede deshacer. Una bonificación de bajo monto otorgada por error se absorbe; un servicio dado de baja por error genera un cliente perdido y un posible reclamo legal. También pesa la regulación: las decisiones que afectan derechos de las personas suelen exigir intervención humana y una explicación. Y pesa la madurez del modelo: si está mal calibrado o los datos derivan, conviene bajar un nivel."},

    {"tipo": "diagrama", "titulo": "Motor de decisión de Conecta",
     "subtitulo": "Reglas primero, modelo después y todo queda registrado",
     "nodos": [
         {"id": "c", "texto": "Reclamo", "x": 0.7, "y": 3.5, "w": 1.7, "h": 0.9, "estilo": "celeste"},
         {"id": "r", "texto": "Reglas de servicio", "x": 2.9, "y": 3.5, "w": 2.0, "h": 0.9, "estilo": "negro"},
         {"id": "d", "texto": "Acción directa", "x": 2.9, "y": 1.75, "w": 2.0, "h": 0.8, "estilo": "oscuro"},
         {"id": "m", "texto": "Modelo: p(urgente)", "x": 5.6, "y": 3.5, "w": 2.0, "h": 0.9},
         {"id": "u", "texto": "Umbral por costos", "x": 8.2, "y": 2.4, "w": 1.6, "h": 3.1, "estilo": "negro"},
         {"id": "v", "texto": "Visita prioritaria", "x": 10.9, "y": 2.6, "w": 1.8, "h": 0.8, "estilo": "oscuro"},
         {"id": "dr", "texto": "Diagnóstico remoto", "x": 10.9, "y": 4.5, "w": 1.8, "h": 0.8, "estilo": "oscuro"},
         {"id": "g", "texto": "Registro de cada decisión: entrada, versiones, p, regla y acción",
          "x": 2.9, "y": 5.95, "w": 6.9, "h": 0.75, "estilo": "nota"},
     ],
     "flechas": [["c", "r"], ["r", "d", "R1 a R3"], ["r", "m", "resto"], ["m", "u"],
                 ["u", "v", "p ≥ 0,20"], ["u", "dr", "p < 0,20"]],
     "notas": "Este es el esqueleto del motor. Las reglas de servicio van primero porque expresan políticas que no se negocian: un corte de más de 24 horas siempre se bonifica, sin importar lo que diga el modelo. Los reclamos que no resuelve una regla pasan al modelo, que estima la probabilidad de urgencia, y el umbral convierte esa probabilidad en una acción. Cada decisión se registra con la entrada, las versiones del modelo y de las reglas, la probabilidad, la regla aplicada y la acción: sin eso no hay auditoría posible."},

    {"tipo": "tabla", "titulo": "Tabla de decisión",
     "subtitulo": "Cada fila es una regla; se aplica la primera que se cumple",
     "encabezados": ["Regla", "Tipo de reclamo", "Condición", "Acción"],
     "anchos": [1.3, 2.6, 3.6, 4.4],
     "filas": [
         ["R1", "Corte", "24 h o más sin servicio", "Bonificar y abrir visita"],
         ["R2", "Facturación", "Monto en disputa > $50.000", "Escalar a una persona"],
         ["R3", "Facturación", "Monto en disputa ≤ $50.000", "Responde el asistente (RAG)"],
         ["R4", "Corte o lentitud", "p(urgente) ≥ 0,20", "Visita prioritaria"],
         ["R5", "Corte o lentitud", "p(urgente) < 0,20", "Diagnóstico remoto"],
     ],
     "notas": "Una tabla de decisión ordena las reglas en filas con condiciones y acciones, y la hace legible para el área de negocio. Hay que definir la política de aplicación: acá gana la primera fila que se cumple. Revisen dos propiedades: cobertura, que todo reclamo caiga en alguna fila, y ausencia de contradicciones, que dos filas no den acciones distintas para el mismo caso. Las tablas se versionan igual que el modelo, y cada fila debería tener al menos una prueba automática."},

    {"tipo": "metricas", "titulo": "Matriz de costos",
     "subtitulo": "Cuánto le cuesta a Conecta cada resultado del modelo de prioridad",
     "items": [
         {"valor": "3.000", "etiqueta": "Pesos por falso positivo (C_FP): priorizar uno no urgente"},
         {"valor": "12.000", "etiqueta": "Pesos por falso negativo (C_FN): no priorizar uno urgente"},
         {"valor": "0", "etiqueta": "Pesos por acierto: medimos costos relativos"},
         {"valor": "4 a 1", "etiqueta": "Un falso negativo cuesta lo mismo que cuatro falsos positivos"},
     ],
     "imagen": "riesgo",
     "notas": "Para decidir con costos necesitamos que el negocio ponga precio a cada error. En Conecta, priorizar un reclamo que no era urgente cuesta una visita técnica de más, unos 3.000 pesos. No priorizar uno urgente cuesta una bonificación, horas de cliente sin servicio y riesgo de baja: estimamos 12.000 pesos. Los aciertos valen cero porque medimos costos relativos: si un acierto también tuviera costo, se resta en la fórmula general. Los números son del caso ficticio; en el trabajo práctico tienen que justificar de dónde salen los suyos."},

    {"tipo": "pasos", "titulo": "Umbral óptimo",
     "subtitulo": "Priorizar cuando el costo esperado de hacerlo es menor",
     "pasos": [
         {"titulo": "Priorizar", "texto": "Costo esperado: (1 − p) · C_FP"},
         {"titulo": "No priorizar", "texto": "Costo esperado: p · C_FN"},
         {"titulo": "Comparar", "texto": "Priorizar si p · C_FN > (1 − p) · C_FP"},
         {"titulo": "Despejar", "texto": "p* = C_FP / (C_FP + C_FN)"},
     ],
     "nota": "Conecta: 3.000 / (3.000 + 12.000) = 0,20. Vale si p está calibrada; si no, elegí el umbral en validación.",
     "imagen": "lapiz",
     "alto": 1.3,
     "notas": "Si el modelo dice que un reclamo es urgente con probabilidad p, priorizarlo cuesta C_FP solo cuando no era urgente, o sea (1 − p) por C_FP. No priorizarlo cuesta C_FN cuando sí era urgente, p por C_FN. Conviene priorizar cuando el segundo supera al primero, y despejando sale el umbral p* = C_FP / (C_FP + C_FN). Con los costos de Conecta da 0,20, muy lejos del 0,5 por defecto. La fórmula supone probabilidades calibradas: si el modelo dice 0,3, tiene que acertar cerca del 30 por ciento de esas veces."},

    {"tipo": "grafico", "titulo": "Dónde se cruzan los costos",
     "subtitulo": "Costo esperado de cada decisión según la probabilidad de urgencia",
     "tipo_grafico": "linea",
     "categorias": ["0", "0,1", "0,2", "0,3", "0,4", "0,5"],
     "series": {"Priorizar: (1 − p) · 3.000": [3000, 2700, 2400, 2100, 1800, 1500],
                "No priorizar: p · 12.000": [0, 1200, 2400, 3600, 4800, 6000]},
     "eje_x": "Probabilidad de urgencia (p)", "eje_y": "Costo esperado ($)",
     "y_min": 0, "y_max": 6000,
     "comentario": ["Las rectas se cruzan en p = 0,20", "Con p = 0,30: $2.100 contra $3.600",
                    "Con umbral 0,5, ese reclamo no se priorizaba", "Si cambian los costos, cambia el umbral"],
     "notas": "El gráfico muestra las dos rectas de costo esperado. A la izquierda del cruce conviene no priorizar; a la derecha, priorizar. Un reclamo con p = 0,30 cuesta en promedio 2.100 pesos si lo priorizamos y 3.600 si no: hay que priorizarlo, aunque con el umbral 0,5 se descartaba. Lo importante: si el costo de la visita sube, el umbral se mueve sin reentrenar el modelo. El modelo estima probabilidades; la decisión la ponen los costos."},

    {"tipo": "filas", "titulo": "Asignar técnicos con PL",
     "subtitulo": "Programación lineal: variables, objetivo y restricciones",
     "ancho_etiqueta": 2.4,
     "filas": [
         ["Variables", "x_ij = 1 si el técnico i atiende la visita j, 0 si no"],
         ["Objetivo", "Minimizar los minutos de viaje: Σ t_ij · x_ij"],
         ["Cada visita", "La atiende un solo técnico: Σ_i x_ij = 1"],
         ["Capacidad", "Cada técnico hace a lo sumo 2 visitas: Σ_j x_ij ≤ 2"],
         ["Dominio", "0 ≤ x_ij ≤ 1; con esta estructura la solución sale entera"],
     ],
     "notas": "Después de decidir qué reclamos llevan visita, hay que decidir quién va. Lo planteamos como programación lineal: una variable por par técnico-visita, un objetivo que minimiza los minutos de viaje y restricciones de cobertura y capacidad. Este problema de asignación tiene una estructura especial, la matriz de restricciones es totalmente unimodular, y por eso el óptimo de la relajación lineal ya es entero. Si agregamos restricciones arbitrarias, hay que declarar las variables enteras y usar programación lineal entera."},

    {"tipo": "tabla", "titulo": "Heurísticas de ruteo",
     "subtitulo": "Cuando el óptimo exacto es caro, una buena solución rápida alcanza",
     "encabezados": ["Método", "Idea", "Cuándo usarlo"],
     "filas": [
         ["Programación lineal o entera", "Óptimo con un solver como HiGHS o CBC", "Problemas medianos con reglas claras"],
         ["Voraz", "Cada visita al técnico libre más cercano", "Respuesta en milisegundos"],
         ["Vecino más cercano", "Ir siempre al punto pendiente más próximo", "Primera ruta del día"],
         ["Búsqueda local (2-opt)", "Invertir tramos de la ruta si acortan", "Mejorar una solución inicial"],
         ["Metaheurísticas", "Recocido simulado, algoritmos genéticos", "Ruteo grande con ventanas horarias"],
     ],
     "notas": "Asignar visitas se resuelve bien con programación lineal. Ordenar las visitas de cada técnico es un problema de ruteo, pariente del viajante, y su versión exacta crece muy rápido con el tamaño. En la práctica se arma una solución inicial voraz o por vecino más cercano y se mejora con búsqueda local, como 2-opt, que invierte un tramo de la ruta si eso la acorta. Para flotas grandes con ventanas horarias se usan metaheurísticas o librerías como OR-Tools. Hoy solo lo introducimos."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Motor de decisión con umbrales y reglas",
     "notas": "Pasamos a la parte práctica: armamos el motor de decisión de Conecta en Python."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "El motor de decisión de Conecta, de punta a punta",
     "imagen": "engranajes",
     "objetivo": "Convertir probabilidades en acciones con reglas, un umbral por costos y una asignación óptima.",
     "pasos": ["Entrenar un clasificador y estimar p(urgente)", "Calcular el umbral teórico y el empírico",
               "Comparar el costo total contra el umbral 0,5", "Codificar la tabla de decisión con su regla",
               "Asignar visitas a técnicos con linprog"],
     "herramientas": ["Python", "scikit-learn", "SciPy", "NumPy"],
     "notas": "Trabajamos con datos sintéticos para que todos tengan los mismos números. Primero comparamos el umbral teórico con el que minimiza el costo en validación. Después codificamos la tabla de decisión devolviendo siempre la regla aplicada, que va al registro. Por último resolvemos la asignación de técnicos. Al final, adapten el motor al dominio de su trabajo práctico."},

    {"tipo": "codigo", "titulo": "Umbral por costos",
     "subtitulo": "Teórico frente a empírico en el conjunto de validación",
     "archivo": "umbral.py",
     "codigo": """import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.85],
                           random_state=0)
X_tr, X_va, y_tr, y_va = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=0)
p = LogisticRegression().fit(X_tr, y_tr).predict_proba(X_va)[:, 1]
C_FP, C_FN = 3_000, 12_000           # pesos por error

def costo(umbral):
    pred = p >= umbral
    fp = np.sum(pred & (y_va == 0))
    fn = np.sum(~pred & (y_va == 1))
    return fp * C_FP + fn * C_FN
teorico = C_FP / (C_FP + C_FN)       # 0.20
grilla = np.arange(0.05, 0.96, 0.01)
empirico = grilla[np.argmin([costo(u) for u in grilla])]
print(f"teórico {teorico:.2f} | empírico {empirico:.2f}")
print(f"costo 0.50: {costo(0.5):,} | 0.20: {costo(teorico):,}")""",
     "explicacion": ["15 % de urgentes, como en Conecta", "Costo total = FP · C_FP + FN · C_FN",
                     "Grilla de umbrales sobre validación", "Nunca elijas el umbral con la prueba"],
     "notas": "Generamos 20.000 reclamos sintéticos con un 15 por ciento de urgentes y entrenamos una regresión logística, que suele dar probabilidades razonablemente calibradas. La función costo cuenta falsos positivos y falsos negativos para un umbral y los multiplica por su precio. Después buscamos en una grilla el umbral de menor costo en validación y lo comparamos con el teórico. El umbral se elige en validación: si lo eligen mirando la prueba, la estimación final queda optimista."},

    {"tipo": "codigo", "titulo": "Tabla de decisión en Python",
     "subtitulo": "Cada acción devuelve la regla que la justifica",
     "archivo": "decision.py",
     "codigo": """UMBRAL = 0.20  # C_FP / (C_FP + C_FN)

def decidir(r):
    \"\"\"Devuelve (acción, regla) para un reclamo.\"\"\"
    if r["tipo"] == "corte" and r["horas_corte"] >= 24:
        return "bonificar_y_visitar", "R1: corte de 24 h o más"
    if r["tipo"] == "facturacion":
        if r["monto_disputa"] > 50_000:
            return "escalar_a_persona", "R2: monto alto en disputa"
        return "responder_asistente", "R3: consulta de facturación"
    if r["p_urgente"] >= UMBRAL:
        return "visita_prioritaria", f"R4: p={r['p_urgente']:.2f}"
    return "diagnostico_remoto", f"R5: p={r['p_urgente']:.2f}"

reclamos = [
    {"tipo": "corte", "horas_corte": 30, "p_urgente": 0.90},
    {"tipo": "facturacion", "monto_disputa": 80_000},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.35},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.08},
]
for r in reclamos:
    print(decidir(r))""",
     "explicacion": ["El orden de los if es la política", "R1 gana aunque el modelo dude",
                     "El motivo va al registro", "Una prueba por regla"],
     "notas": "La tabla de decisión se traduce en una función con condiciones en el mismo orden que las filas. Devolver la regla junto con la acción es lo que después nos permite auditar. Corran el ejemplo: el corte de 30 horas se bonifica por R1, la disputa de 80.000 pesos se escala, el reclamo de lentitud con p = 0,35 va a visita prioritaria y el de p = 0,08 a diagnóstico remoto. Como ejercicio, escriban con pytest una prueba por fila."},

    {"tipo": "metricas", "titulo": "Qué obtuvimos",
     "subtitulo": "umbral.py sobre 6.000 reclamos de validación: el costo baja un 20 %",
     "items": [
         {"valor": "0,20", "etiqueta": "Umbral teórico por costos"},
         {"valor": "0,18", "etiqueta": "Umbral de menor costo en validación"},
         {"valor": "5,37 M", "etiqueta": "Pesos con umbral 0,5: 122 FP y 417 FN"},
         {"valor": "4,32 M", "etiqueta": "Pesos con umbral 0,20: 572 FP y 217 FN"},
     ],
     "imagen": "premio",
     "notas": "El umbral teórico y el empírico casi coinciden, lo que indica que las probabilidades están bien calibradas. Bajar el umbral de 0,5 a 0,20 multiplica los falsos positivos, pero cada uno cuesta la cuarta parte que un falso negativo, y el costo total baja cerca de un 20 por ciento. Fíjense que la exactitud empeora con el umbral 0,20: optimizar exactitud y optimizar costo no es lo mismo."},

    {"tipo": "codigo", "titulo": "Asignación con linprog",
     "subtitulo": "Cinco visitas, tres técnicos y dos visitas por turno",
     "archivo": "asignacion.py",
     "codigo": """import numpy as np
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
print("minutos totales:", res.fun)""",
     "explicacion": ["Costo: minutos de viaje", "A_eq: cada visita, un técnico", "A_ub: tope de 2 por técnico",
                     "Resultado: 80 minutos en total", "Con reglas extra, usá milp"],
     "notas": "Aplanamos la matriz de variables en un vector de 15 posiciones. np.kron arma las restricciones sin escribir filas a mano: A_eq suma por columna, una visita por técnico, y A_ub suma por fila, la capacidad. El solver HiGHS devuelve Ana con V1 y V4, Beto con V2 y V5 y Caro con V3, en 80 minutos. Si agregan restricciones que rompen la estructura, como pares de visitas que no pueden ir juntas, usen scipy.optimize.milp con variables enteras, o PuLP."},

    {"tipo": "tarjetas", "titulo": "Entrega 3 del TP: hoy",
     "subtitulo": "Servicio en producción, unidad 4",
     "tarjetas": [
         {"titulo": "Servicio", "items": ["API en Docker", "Modelo del registro"]},
         {"titulo": "Contrato", "items": ["Entrada y salida validadas", "Errores claros"]},
         {"titulo": "Calidad", "items": ["Pruebas automáticas", "CI básico en cada push"]},
         {"titulo": "Operación", "items": ["Datos y modelos versionados", "Logs y métricas"]},
     ],
     "nota": "Criterio central: el servicio levanta desde cero siguiendo el README del repositorio.",
     "imagen": "equipo_bandera",
     "notas": "Hoy cierra la Entrega 3. Tiene que haber una API en un contenedor Docker que sirva el modelo tomado del registro, con un contrato de entrada y salida validado, pruebas automáticas, un CI básico que corra en cada push, datos y modelos versionados y logs y métricas del servicio. La corrección vuelve en siete días. La Entrega 4, en la semana 12, agrega sobre este servicio el motor de decisión que empezamos hoy."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Con C_FP = $1.000 y C_FN = $4.000 y p calibrada, ¿cuál es el umbral óptimo?",
     "imagen": "pensando",
     "opciones": ["0,50", "0,25", "0,20", "0,80"],
     "correcta": 2,
     "notas": "El umbral es C_FP / (C_FP + C_FN) = 1.000 / 5.000 = 0,20. El 0,25 sale de dividir 1.000 por 4.000, olvidando sumar los dos costos en el denominador. El 0,80 es el complemento, que correspondería a invertir los costos. El 0,50 solo es óptimo cuando los dos errores cuestan lo mismo."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "¿Cuándo conviene dejar una decisión en el nivel «recomienda» en vez de automatizarla?",
     "imagen": "si_no",
     "opciones": ["Cuando hay miles de casos por minuto", "Cuando el error es caro y difícil de revertir",
                  "Cuando el modelo está bien calibrado", "Cuando la acción es una bonificación chica"],
     "correcta": 1,
     "notas": "Si equivocarse es caro o no se puede deshacer, como dar de baja un servicio, conviene que una persona confirme. Miles de casos por minuto empujan hacia automatizar, porque nadie puede revisarlos. Un modelo bien calibrado es una condición para dar más autonomía, no menos. Y una bonificación chica es el ejemplo típico de acción barata y reversible que se automatiza."},

    {"tipo": "cierre", "detalle": "Decisión secuencial, humano en el circuito y explicabilidad",
     "notas": "La próxima clase vemos decisiones que se encadenan en el tiempo, con procesos de Markov y aprendizaje por refuerzo, cómo meter a una persona en el circuito cuando el modelo duda y cómo explicar cada decisión con SHAP. Traigan el motor de hoy funcionando: lo vamos a extender."},
]
