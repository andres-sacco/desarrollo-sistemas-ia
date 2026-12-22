ARCHIVO = "DSIA_S14_Evaluacion_en_produccion_equidad_y_LLMs"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Pruebas A/B, robustez, equidad, interpretabilidad y evaluación de LLMs",
     "notas": "Hoy cerramos la unidad 6. La clase pasada evaluamos el modelo con datos guardados; hoy evaluamos el sistema funcionando: pruebas A/B, modo sombra y bucles de retroalimentación. Después vemos robustez, equidad entre zonas, interpretabilidad con SHAP y LIME, y cómo evaluar un asistente con LLM y RAG. Hoy también se entrega la Entrega 4 del trabajo práctico."},

    {"tipo": "tarjetas", "titulo": "Agenda de hoy",
     "subtitulo": "Del modelo evaluado en el notebook al sistema evaluado en producción",
     "tarjetas": [
         {"titulo": "Producción", "items": ["Pruebas A/B", "Modo sombra", "Bucles de retroalimentación"]},
         {"titulo": "Equidad", "items": ["Robustez", "Fuera de distribución", "Paridad y oportunidad"]},
         {"titulo": "Interpretar", "items": ["SHAP y LIME", "Global y local"]},
         {"titulo": "LLMs y RAG", "items": ["LLM como juez", "Fidelidad", "Recall@k"]},
     ],
     "nota": "En el laboratorio auditamos la equidad del motor de Conecta y evaluamos su asistente RAG.",
     "imagen": "tableros",
     "notas": "Una métrica offline alta no garantiza que el sistema mejore el negocio. Por eso hoy pasamos a la evaluación en producción y a tres preguntas que la exactitud no responde: si el sistema aguanta datos raros, si trata igual a los distintos grupos y si podemos explicar sus decisiones. Cerramos con la evaluación de LLMs, que tiene sus propios problemas."},

    {"tipo": "pasos", "titulo": "Diseño de una prueba A/B",
     "subtitulo": "Todo se decide antes de empezar, no al mirar los resultados",
     "pasos": [
         {"titulo": "Hipótesis", "texto": "El modelo B reduce los reclamos repetidos frente al modelo A"},
         {"titulo": "Métrica", "texto": "Una métrica primaria: reclamos repetidos a 7 días"},
         {"titulo": "Asignación", "texto": "Al azar por cliente, no por reclamo, para no mezclar efectos"},
         {"titulo": "Muestra", "texto": "Calcular el tamaño y la duración antes de arrancar"},
         {"titulo": "Decisión", "texto": "Analizar al final con la regla fijada de antemano"},
     ],
     "nota": "Sumá métricas de resguardo: el tiempo de resolución y el costo de visitas no deben empeorar.",
     "imagen": "estrategia",
     "alto": 1.5,
     "notas": "Una prueba A/B compara dos versiones con asignación aleatoria, lo que permite atribuir la diferencia al cambio y no a otra causa. En Conecta, el grupo A usa el modelo de prioridad actual y el B, el nuevo. Asignamos por cliente porque un mismo cliente reclama varias veces: si cada reclamo cayera en un grupo distinto, los grupos se contaminarían. La métrica primaria es una sola y se fija antes; las de resguardo vigilan que no ganemos en una cosa perdiendo en otra."},

    {"tipo": "metricas", "titulo": "¿Cuánto tiene que durar?", "imagen": "calendario",
     "subtitulo": "Tamaño de muestra para detectar una baja de 2 puntos en los reclamos repetidos",
     "items": [
         {"valor": "20 %", "etiqueta": "Tasa actual de reclamos repetidos a 7 días"},
         {"valor": "2 pp", "etiqueta": "Efecto mínimo que nos interesa: de 20 % a 18 %"},
         {"valor": "≈ 6.000", "etiqueta": "Clientes por grupo con α = 0,05 y potencia 0,8"},
         {"valor": "14 días", "etiqueta": "Dos semanas completas, más 7 días para medir"},
     ],
     "nota": "n = (1,96 + 0,84)² × (0,20 × 0,80 + 0,18 × 0,82) / 0,02² ≈ 6.036 por grupo",
     "notas": "Usamos la fórmula de tamaño de muestra para comparar dos proporciones. Con una tasa base del 20 por ciento y un efecto mínimo de 2 puntos, hacen falta unos 6.000 clientes por grupo. Si Conecta asigna 1.000 clientes por día a cada grupo, alcanzaría en una semana, pero corremos dos semanas completas para cubrir los ciclos semanales: los lunes hay más reclamos que los domingos. Además, cada cliente necesita 7 días de seguimiento para saber si repitió el reclamo."},

    {"tipo": "grafico", "titulo": "No mires antes de tiempo",
     "subtitulo": "Prueba A/A simulada: los dos grupos son iguales y aun así aparecen diferencias",
     "tipo_grafico": "barras",
     "categorias": ["1 vez", "2 veces", "5 veces", "10 veces", "20 veces"],
     "series": {"Falsos positivos (%)": [5.2, 8.2, 14.4, 19.3, 24.7]},
     "formato": "0.0",
     "eje_x": "Veces que miramos el resultado y frenamos si p < 0,05",
     "eje_y": "% de pruebas con falso positivo",
     "y_min": 0, "y_max": 30,
     "comentario": ["Prueba A/A: la misma versión en A y B", "20.000 simulaciones de 20 días", "Sin efecto real, esperamos 5 %", "Mirar todos los días lo multiplica por 5",
                    "Fijá la duración antes de empezar", "O usá un método secuencial"],
     "notas": "Este gráfico sale de una simulación: 20.000 pruebas A/A de 20 días con 500 clientes por grupo por día y una tasa del 20 por ciento en ambos grupos. Si miramos una sola vez al final, el 5 por ciento de las pruebas da significativo, como corresponde a alfa 0,05. Si miramos cada día y frenamos apenas vemos p menor a 0,05, casi una de cada cuatro pruebas declara un ganador que no existe. Es el error más común en pruebas A/B. La solución es fijar la duración o usar pruebas secuenciales diseñadas para mirar varias veces."},

    {"tipo": "tabla", "titulo": "Formas de probar en producción",
     "subtitulo": "De menor a mayor exposición de los clientes al modelo nuevo",
     "encabezados": ["Estrategia", "Qué hace", "Qué mide", "En Conecta"],
     "anchos": [2.2, 3.8, 3.0, 3.6],
     "filas": [
         ["Modo sombra", "El modelo nuevo predice en paralelo, pero no decide",
          "Latencia, errores y acuerdo con el actual", "Comparar prioridades sin tocar ningún reclamo"],
         ["Canary", "Una fracción chica del tráfico usa el modelo nuevo",
          "Fallas técnicas con poco impacto", "El 5 % de los reclamos de una zona"],
         ["Prueba A/B", "Asignación aleatoria a A o B con métrica primaria",
          "Efecto causal sobre el negocio", "Reclamos repetidos a 7 días por grupo"],
     ],
     "notas": "Estas estrategias se usan en secuencia. Primero el modo sombra: el modelo nuevo recibe los mismos reclamos y guarda su predicción, pero la decisión la toma el modelo actual; así detectamos errores sin riesgo, aunque no medimos el efecto en el negocio. Después un canary con poco tráfico para validar que el servicio aguanta. Recién entonces la prueba A/B, que es la única que mide el efecto causal."},

    {"tipo": "diagrama", "titulo": "Bucles de retroalimentación",
     "subtitulo": "Las decisiones del sistema cambian los datos con los que se reentrena",
     "nodos": [
         {"id": "m", "texto": "Modelo de prioridad", "x": 0.8, "y": 2.0, "w": 2.5, "h": 1.0},
         {"id": "d", "texto": "Motor de decisión", "x": 4.1, "y": 2.0, "w": 2.5, "h": 1.0},
         {"id": "a", "texto": "Visita rápida o espera", "x": 7.4, "y": 2.0, "w": 2.5, "h": 1.0},
         {"id": "o", "texto": "Resultado observado", "x": 10.2, "y": 2.0, "w": 2.4, "h": 1.0, "estilo": "negro"},
         {"id": "e", "texto": "Etiquetas nuevas", "x": 10.2, "y": 4.3, "w": 2.4, "h": 1.0, "estilo": "negro"},
         {"id": "r", "texto": "Reentrenamiento", "x": 0.8, "y": 4.3, "w": 2.5, "h": 1.0, "estilo": "celeste"},
     ],
     "flechas": [["m", "d"], ["d", "a"], ["a", "o"], ["o", "e"], ["e", "r", "solo de los casos atendidos"],
                 ["r", "m"]],
     "nota": "Mantené un grupo chico de exploración y medí el negocio, no solo el acuerdo con el modelo viejo.",
     "notas": "El sistema solo ve el resultado de lo que eligió hacer. Si un reclamo no se priorizó, no sabemos si era urgente hasta que el cliente vuelve a reclamar, o nunca. Si reentrenamos con esas etiquetas, el modelo aprende de sus propias decisiones y puede reforzar sus errores: por ejemplo, una zona poco priorizada genera pocas etiquetas de urgencia y queda cada vez menos priorizada. Un grupo chico de exploración con decisiones aleatorias y las métricas de negocio ayudan a cortar el bucle."},

    {"tipo": "cajas", "titulo": "Pruebas de robustez",
     "subtitulo": "¿Qué pasa cuando los datos no se parecen a los de entrenamiento?",
     "cajas": [
         {"titulo": "Perturbaciones", "items": ["Errores de tipeo en el texto", "Campos faltantes o fuera de rango",
                                               "Un cambio mínimo no debe invertir la prioridad"]},
         {"titulo": "Fuera de distribución", "items": ["Un plan de fibra que el modelo no vio",
                                                      "Una zona nueva sin historial",
                                                      "Detectarlo y escalar a una persona"]},
     ],
     "imagen": "seguridad",
     "notas": "Una prueba de robustez perturba las entradas a propósito y mide cuánto cambia la salida. En Conecta, si cambiar 'sin servicio' por 'sin servisio' baja la prioridad de urgente a normal, el modelo es frágil. Los datos fuera de distribución son otro problema: cuando Conecta lanza un plan de fibra nuevo, el modelo nunca vio esa categoría y su probabilidad no es confiable. Lo correcto es detectar esos casos, por ejemplo con un control de rango o de categorías desconocidas, y mandarlos a una persona."},

    {"tipo": "filas", "titulo": "Criterios de equidad",
     "subtitulo": "A es la zona, Y el urgente real e Ŷ la predicción del modelo",
     "ancho_etiqueta": 3.3,
     "filas": [
         ["Paridad demográfica", "Misma tasa de reclamos marcados urgentes en cada zona: P(Ŷ = 1 | A = a) igual"],
         ["Igualdad de oportunidades", "Misma tasa de detección entre los urgentes reales: P(Ŷ = 1 | Y = 1, A = a) igual"],
         ["Probabilidades igualadas", "Iguales tasas de verdaderos y de falsos positivos en cada zona"],
         ["Compromiso", "Si las tasas base difieren entre zonas, no se pueden cumplir todos a la vez"],
     ],
     "notas": "La paridad demográfica solo mira las predicciones: pide que cada zona reciba la misma proporción de reclamos priorizados. La igualdad de oportunidades mira solo a los que realmente eran urgentes y pide que el modelo los detecte en la misma proporción en cada zona. Las probabilidades igualadas exigen además la misma tasa de falsos positivos. Cuando las tasas base son distintas, estos criterios entran en conflicto entre sí, y también con la calibración por grupo: hay que elegir cuál importa según el daño que queremos evitar."},

    {"tipo": "tabla", "titulo": "Ejemplo: urbana y rural",
     "subtitulo": "Se cumple la paridad demográfica, pero no la igualdad de oportunidades",
     "encabezados": ["Métrica", "Urbana", "Rural", "Brecha"],
     "anchos": [4.4, 3.0, 3.0, 1.6],
     "filas": [
         ["Reclamos auditados", "1.000", "400", "—"],
         ["Urgentes reales (tasa base)", "300 (30 %)", "160 (40 %)", "—"],
         ["Marcados urgentes por el modelo", "300", "120", "—"],
         ["Tasa de selección", "300 / 1.000 = 0,30", "120 / 400 = 0,30", "0,00"],
         ["Urgentes detectados (VP)", "240", "96", "—"],
         ["Tasa de verdaderos positivos", "240 / 300 = 0,80", "96 / 160 = 0,60", "0,20"],
     ],
     "notas": "Las dos zonas reciben el 30 por ciento de reclamos priorizados, así que hay paridad demográfica. Pero de los urgentes reales, el modelo detecta el 80 por ciento en la zona urbana y solo el 60 por ciento en la rural: 4 de cada 10 cortes rurales urgentes esperan como si fueran normales. Si bajamos el umbral en la zona rural para subir su tasa de verdaderos positivos, aumenta su tasa de selección y se rompe la paridad. En Conecta el daño que importa es dejar sin atender un corte urgente, así que priorizamos la igualdad de oportunidades. Estos son los mismos números que calculamos en el laboratorio."},

    {"tipo": "tarjetas", "titulo": "SHAP y LIME",
     "subtitulo": "Dos formas de explicar por qué el modelo predijo lo que predijo",
     "tarjetas": [
         {"titulo": "SHAP", "items": ["Valores de Shapley", "Base + aportes = salida", "Local y global"]},
         {"titulo": "LIME", "items": ["Perturba el caso", "Ajusta un modelo lineal local", "Puede variar entre corridas"]},
         {"titulo": "Global o local", "items": ["Global: qué pesa en el modelo", "Local: por qué este reclamo"]},
     ],
     "nota": "En Conecta, cada decisión guarda los tres aportes SHAP más grandes junto con la probabilidad.",
     "imagen": "busqueda",
     "notas": "SHAP reparte la diferencia entre la salida del modelo para un caso y la salida promedio entre las variables, usando los valores de Shapley de la teoría de juegos; los aportes suman exactamente esa diferencia. Promediando el valor absoluto de los aportes en muchos casos obtenemos una importancia global. LIME genera vecinos perturbados del caso y ajusta un modelo lineal simple que imita al original solo en esa zona; es rápido pero su explicación puede cambiar entre corridas. Por ejemplo, un reclamo urgente puede explicarse por 'sin servicio' en el texto, cuatro reclamos previos y zona rural."},

    {"tipo": "letras", "titulo": "Cómo evaluar un LLM",
     "subtitulo": "Ninguna forma alcanza sola: se combinan",
     "imagen": "verdadero_falso",
     "items": [
         {"letra": "B", "titulo": "Benchmarks", "texto": "Miden capacidades generales, no tu tarea"},
         {"letra": "J", "titulo": "LLM como juez", "texto": "Un modelo puntúa con una rúbrica; escala barato"},
         {"letra": "S", "titulo": "Sesgos del juez", "texto": "Posición, longitud y autopreferencia"},
         {"letra": "H", "titulo": "Evaluación humana", "texto": "Referencia de calidad, cara y lenta: calibra al juez"},
     ],
     "notas": "Los benchmarks públicos sirven para elegir un modelo base, pero no dicen si responde bien sobre los procedimientos de Conecta, y pueden estar contaminados porque el modelo los vio al entrenar. El LLM como juez permite evaluar miles de respuestas, pero tiene sesgos conocidos: prefiere la opción que aparece primero, las respuestas más largas y las generadas por su misma familia de modelos. Por eso se alterna el orden, se fija una rúbrica y se mide el acuerdo con una muestra evaluada por personas."},

    {"tipo": "diagrama", "titulo": "Qué medir en un RAG",
     "subtitulo": "Se evalúa por separado lo que se recupera y lo que se genera",
     "nodos": [
         {"id": "q", "texto": "Pregunta del operador", "x": 0.8, "y": 2.0, "w": 2.4, "h": 1.0, "estilo": "celeste"},
         {"id": "r", "texto": "Recuperador", "x": 3.9, "y": 2.0, "w": 2.4, "h": 1.0},
         {"id": "c", "texto": "Contexto: k procedimientos", "x": 7.0, "y": 2.0, "w": 2.6, "h": 1.0, "estilo": "negro"},
         {"id": "g", "texto": "Generador (LLM)", "x": 10.3, "y": 2.0, "w": 2.3, "h": 1.0},
         {"id": "resp", "texto": "Respuesta", "x": 10.3, "y": 4.0, "w": 2.3, "h": 1.0, "estilo": "negro"},
         {"id": "m1", "texto": ["Recuperación", "Recall@k: relevantes en los k primeros / total de relevantes",
                                "Relevancia del contexto: cuánto de lo recuperado sirve"],
          "x": 0.8, "y": 3.9, "w": 8.8, "h": 1.3, "estilo": "nota"},
         {"id": "m2", "texto": ["Generación", "Fidelidad: cada afirmación está respaldada por el contexto",
                                "Corrección: coincide con la respuesta de referencia"],
          "x": 0.8, "y": 5.5, "w": 11.8, "h": 1.3, "estilo": "nota"},
     ],
     "flechas": [["q", "r"], ["r", "c"], ["c", "g"], ["g", "resp"]],
     "notas": "Si el asistente de Conecta responde mal, primero hay que saber dónde falla. Si el recuperador no trajo el procedimiento correcto, el generador no puede responder bien: eso se mide con recall@k sobre un conjunto de preguntas con los procedimientos relevantes marcados. Si el contexto era correcto pero la respuesta agrega pasos que no están ahí, el problema es de fidelidad. Por ejemplo, si una pregunta tiene dos procedimientos relevantes y en los 3 primeros aparece uno, su recall@3 es 0,5."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Auditoría de equidad y evaluación de un RAG",
     "notas": "Pasamos a la práctica: auditamos la equidad del motor de decisión y evaluamos el asistente de procedimientos. Trabajamos con el registro de decisiones de la Entrega 4 y con el RAG de la semana 4. Lo que produzcan hoy va directo a la sección de evaluación del informe."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Auditamos el motor de decisión y el asistente de Conecta",
     "imagen": "lupa_datos",
     "objetivo": "Medir brechas de equidad por zona y evaluar el recuperador y la fidelidad del asistente RAG.",
     "pasos": ["Cargar el registro de decisiones con zona, real y predicho",
               "Calcular selección y TPR por zona con MetricFrame",
               "Armar 20 preguntas con relevantes y respuesta de referencia",
               "Medir recall@1 y recall@3 del recuperador",
               "Puntuar la fidelidad con la rúbrica, a mano y con un juez"],
     "herramientas": ["pandas", "fairlearn", "scikit-learn", "LLM"],
     "notas": "El laboratorio tiene dos partes. En la primera usamos el registro de decisiones que arma cada grupo en la Entrega 4 para calcular métricas por subgrupo con fairlearn, o a mano con pandas si prefieren. En la segunda armamos un pequeño conjunto de evaluación para el RAG de la semana 4: preguntas, procedimientos relevantes y respuesta de referencia. Todo lo que hagan hoy entra en la sección de evaluación de la entrega. Para que entre en dos horas, las 20 preguntas de Conecta se dan armadas en laboratorios/semana11: en clase se calculan las métricas de equidad y el recall@k, y se puntúa a mano la fidelidad de 5 respuestas. El juez LLM queda de tarea."},

    {"tipo": "codigo", "titulo": "Auditoría de equidad",
     "subtitulo": "Tasa de selección y de verdaderos positivos por zona",
     "archivo": "equidad.py",
     "codigo": """import pandas as pd
from fairlearn.metrics import (MetricFrame, selection_rate,
                               true_positive_rate)

# En el TP: df = pd.read_csv("decisiones.csv")
def bloque(zona, y, p, n):
    return pd.DataFrame({"zona": [zona] * n, "y": y, "p": p})

df = pd.concat([
    bloque("urbana", 1, 1, 240), bloque("urbana", 1, 0, 60),
    bloque("urbana", 0, 1, 60), bloque("urbana", 0, 0, 640),
    bloque("rural", 1, 1, 96), bloque("rural", 1, 0, 64),
    bloque("rural", 0, 1, 24), bloque("rural", 0, 0, 216)])
mf = MetricFrame(
    metrics={"sel": selection_rate, "tpr": true_positive_rate},
    y_true=df["y"], y_pred=df["p"], sensitive_features=df["zona"])
print(mf.by_group)     # sel 0,30 y 0,30; tpr 0,80 y 0,60
print(mf.difference()) # brechas: sel 0,00; tpr 0,20

# Lo mismo a mano con pandas
print(df.groupby("zona")["p"].mean())               # paridad
print(df[df["y"] == 1].groupby("zona")["p"].mean())  # oportunidad""",
     "explicacion": ["Reconstruye el ejemplo de urbana y rural", "MetricFrame calcula cada métrica por grupo",
                     "difference: brecha máxima entre grupos", "Con pandas: media de p por zona"],
     "notas": "La función bloque arma filas repetidas para reconstruir exactamente la tabla que vimos; en el trabajo práctico, en cambio, leen su registro de decisiones. MetricFrame recibe un diccionario de métricas, los valores reales, los predichos y la variable sensible, y devuelve las métricas por grupo. El método difference da la brecha máxima entre grupos: cero en selección y 0,20 en tasa de verdaderos positivos. La versión con pandas muestra que no hay magia: la tasa de selección es la media de las predicciones, y la de verdaderos positivos es esa misma media filtrando los urgentes reales."},

    {"tipo": "codigo", "titulo": "Recall@k del recuperador",
     "subtitulo": "Conjunto de evaluación con procedimientos relevantes y respuesta de referencia",
     "archivo": "recall.py",
     "codigo": """from sklearn.feature_extraction.text import TfidfVectorizer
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
    print(f"recall@{k} = {sum(r) / len(r):.2f}")   # 0.50 y 1.00""",
     "notas": "Usamos un recuperador léxico con TF-IDF para que el ejemplo corra sin servicios externos; en el TP reemplazan buscar por el recuperador de su RAG. El resultado es recall@1 de 0,50 y recall@3 de 1,00. Vale la pena mirar por qué falla en k igual a 1: en la primera pregunta, el procedimiento de fibra le gana al de facturación porque comparte la palabra 'la', y en la segunda solo uno de los dos relevantes entra en el primer lugar. Así se ve que un recuperador léxico sin palabras vacías filtradas es frágil, y que conviene medir con más de un k."},

    {"tipo": "filas", "titulo": "Rúbrica de fidelidad",
     "subtitulo": "Se aplica a cada respuesta, primero a mano y después con un LLM como juez",
     "ancho_etiqueta": 2.6,
     "filas": [
         ["2 · Fiel", "Todas las afirmaciones están respaldadas por el contexto recuperado"],
         ["1 · Parcial", "Alguna afirmación no está en el contexto, pero no lo contradice"],
         ["0 · Infiel", "Contradice el contexto o inventa un procedimiento"],
         ["Corrección", "Coincide con la respuesta de referencia en la acción indicada: sí o no"],
         ["Prompt al juez", "«Contexto: … Respuesta: … Puntuá de 0 a 2 con la rúbrica y justificá en una línea»"],
         ["Control", "Puntuá 20 respuestas a mano y medí el acuerdo con el juez"],
     ],
     "notas": "La fidelidad no pregunta si la respuesta es correcta, sino si está respaldada por el contexto que se recuperó. Una respuesta puede ser correcta y no fiel, si el modelo usó su conocimiento previo, y eso es un riesgo porque no podemos auditarla. La corrección la medimos contra la respuesta de referencia del conjunto de evaluación. Antes de confiar en el juez, puntuamos 20 respuestas a mano y calculamos qué porcentaje coincide; si el acuerdo es bajo, ajustamos la rúbrica o el prompt."},

    {"tipo": "tarjetas", "titulo": "Entrega 4: semana que viene",
     "subtitulo": "Decisión y evaluación, unidades 5 y 6 (20 % del trabajo práctico)",
     "tarjetas": [
         {"titulo": "Decisión", "items": ["Umbrales por matriz de costos", "Escala los casos dudosos"]},
         {"titulo": "Registro", "items": ["Cada decisión con su SHAP", "Versión de modelo y umbral"]},
         {"titulo": "Evaluación", "items": ["Validación y calibración", "Auditoría de equidad"]},
         {"titulo": "Plan A/B", "items": ["Hipótesis y métrica primaria", "Tamaño y duración"]},
     ],
     "imagen": "equipo_bandera",
     "notas": "La Entrega 4 integra las unidades 5 y 6. El motor de decisión tiene que fijar los umbrales a partir de la matriz de costos de los errores y escalar a una persona los casos dudosos. Cada decisión queda registrada con su explicación SHAP, la versión del modelo y el umbral usado. La evaluación incluye validación, calibración, la auditoría de equidad de hoy y un plan de prueba A/B con hipótesis, métrica primaria, tamaño de muestra y duración calculados. Vence el día anterior a la próxima clase."},

    {"tipo": "pregunta", "numero": 1, "pregunta": "Las dos zonas tienen un 30 % de reclamos marcados urgentes. ¿Qué podemos afirmar?",
     "imagen": "pensando",
     "opciones": ["El modelo es equitativo en todo sentido",
                  "Hay paridad demográfica; falta revisar la igualdad de oportunidades",
                  "Hay igualdad de oportunidades entre las zonas",
                  "Las dos zonas tienen la misma tasa base"],
     "correcta": 1,
     "notas": "La misma tasa de selección solo prueba paridad demográfica. Para hablar de igualdad de oportunidades hay que mirar a los urgentes reales y comparar cuántos detecta el modelo en cada zona; en nuestro ejemplo, 0,80 contra 0,60. La tasa de selección tampoco dice nada sobre la tasa base: en el ejemplo era 30 por ciento en la zona urbana y 40 por ciento en la rural."},

    {"tipo": "pregunta", "numero": 2, "pregunta": "El juez LLM siempre prefiere la respuesta más larga. ¿Qué conviene hacer?",
     "imagen": "quiz",
     "opciones": ["Pedirle respuestas más cortas al generador",
                  "Usar una rúbrica y calibrar el juez con evaluación humana",
                  "Reemplazarlo por un benchmark público",
                  "Aumentar k en el recuperador"],
     "correcta": 1,
     "notas": "El sesgo de longitud es una limitación conocida del LLM como juez. Se mitiga con una rúbrica explícita que puntúe lo que importa, como la fidelidad, y midiendo el acuerdo del juez con una muestra evaluada por personas. Acortar las respuestas esconde el problema sin resolverlo, un benchmark público no evalúa nuestra tarea y el valor de k afecta al recuperador, no al juez."},

    {"tipo": "cierre", "detalle": "Sistemas adaptativos: aprendizaje online y deriva de concepto",
     "notas": "La próxima clase empezamos la unidad 7. Vamos a ver qué pasa cuando los datos cambian con el tiempo, como después de una tormenta, y cómo un sistema puede aprender de a un ejemplo y detectar la deriva. Traigan instalado river. Hoy publicamos el cuestionario de práctica de la unidad 6, sin nota, y la resolución del de la unidad 5."},
]
