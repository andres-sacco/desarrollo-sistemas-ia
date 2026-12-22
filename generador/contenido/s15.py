ARCHIVO = "DSIA_S15_Aprendizaje_online_y_deriva_de_concepto"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Sistemas adaptativos, aprendizaje online y deriva de concepto",
     "notas": "Ayer venció la Entrega 4. Hoy arrancamos la unidad 7. Hasta ahora entrenamos un modelo, lo evaluamos y lo pusimos en producción como si el mundo no cambiara. Hoy vemos qué pasa cuando cambia: cómo un sistema puede aprender de a un ejemplo, cómo detectar que los datos se movieron y qué riesgos tiene dejar que se ajuste solo. En el laboratorio armamos un detector de deriva con river."},

    {"tipo": "letras", "titulo": "Agenda de hoy",
     "subtitulo": "Cuando los datos cambian, el sistema tiene que darse cuenta y ajustarse",
     "imagen": "caminos",
     "items": [
         {"letra": "A", "titulo": "Sistemas adaptativos", "texto": "Lazos de retroalimentación y sus riesgos"},
         {"letra": "O", "titulo": "Aprendizaje online", "texto": "Gradiente online, partial_fit y árboles de Hoeffding"},
         {"letra": "D", "titulo": "Deriva de concepto", "texto": "Tipos, detectores y ventanas deslizantes"},
         {"letra": "L", "titulo": "Laboratorio", "texto": "Detector ADWIN y un árbol de Hoeffding con river"},
     ],
     "notas": "La clase tiene tres bloques de teoría y un laboratorio. Primero vemos qué es un sistema adaptativo y por qué adaptarse sin control es peligroso. Después, cómo aprender de a un ejemplo sin reentrenar todo. Por último, cómo reconocer y detectar la deriva de concepto. El caso es la tormenta que cambia de golpe el patrón de reclamos de Conecta."},

    {"tipo": "diagrama", "titulo": "Lazo de retroalimentación",
     "subtitulo": "Un sistema adaptativo observa el efecto de lo que hace y se corrige",
     "nodos": [
         {"id": "s", "texto": "Sistema: modelo y umbrales", "x": 0.8, "y": 2.0, "w": 3.0, "h": 1.0},
         {"id": "e", "texto": "Entorno: clientes y red", "x": 9.6, "y": 2.0, "w": 3.0, "h": 1.0, "estilo": "negro"},
         {"id": "mo", "texto": "Monitor: error y deriva", "x": 9.6, "y": 5.2, "w": 3.0, "h": 1.0, "estilo": "celeste"},
         {"id": "c", "texto": "Controlador: ¿ajustar?", "x": 0.8, "y": 5.2, "w": 3.0, "h": 1.0, "estilo": "oscuro"},
         {"id": "n", "texto": ["Autoajuste", "El sistema cambia su propio comportamiento según lo que observa"],
          "x": 4.6, "y": 3.25, "w": 4.2, "h": 1.5, "estilo": "nota"},
     ],
     "flechas": [["s", "e", "decisiones"], ["e", "mo", "reclamos y resultados"], ["mo", "c", "señal de alerta"],
                 ["c", "s", "ajuste"]],
     "notas": "Es el mismo lazo de la teoría de control. En Conecta, el sistema prioriza reclamos y decide visitas; el entorno responde con nuevos reclamos y resultados; un monitor mide el error y busca cambios; y un controlador decide si ajustar un umbral o reentrenar. Cuando ese lazo se cierra sin intervención humana hablamos de autoajuste. Más adelante formalizamos este lazo con la arquitectura MAPE-K."},

    {"tipo": "cajas", "titulo": "Riesgos de adaptarse solo",
     "subtitulo": "Un sistema que aprende de lo que recibe también aprende lo que no debe",
     "cajas": [
         {"titulo": "Envenenamiento", "items": ["Clientes que copian 'sin servicio' para ganar prioridad",
                                               "Datos falsos que entran al reentrenamiento"]},
         {"titulo": "Bucles que se refuerzan", "items": ["Menos visitas, menos etiquetas de urgencia",
                                                        "El error se aprende y se amplifica"]},
         {"titulo": "Controles", "items": ["Validar antes de publicar", "Limitar cuánto cambia y avisar a una persona"]},
     ],
     "imagen": "riesgo",
     "notas": "Si el modelo de Conecta aprende en línea del texto de los reclamos, alguien puede descubrir que escribir 'sin servicio' acelera la atención y el modelo termina aprendiendo una señal manipulada: eso es envenenamiento de datos. El segundo riesgo es el bucle que vimos la clase pasada: el sistema aprende de sus propias decisiones. Por eso todo ajuste automático necesita validación contra un conjunto confiable, límites de cuánto puede cambiar y una persona que revise los cambios grandes."},

    {"tipo": "tabla", "titulo": "Lote, incremental u online",
     "subtitulo": "Tres formas de incorporar datos nuevos al modelo",
     "encabezados": ["Modo", "Cómo aprende", "Ventaja", "Límite"],
     "anchos": [2.2, 4.2, 2.8, 3.2],
     "filas": [
         ["Por lotes", "Reentrena con todo el histórico cada cierto tiempo", "Estable y fácil de validar",
          "Reacciona tarde y cuesta cómputo"],
         ["Incremental", "Actualiza con lotes chicos nuevos, sin volver a empezar", "Barato; no guarda todo",
          "Puede olvidar lo viejo"],
         ["Online", "Aprende de a un ejemplo apenas llega su etiqueta", "Reacciona rápido",
          "Sensible al ruido y a la manipulación"],
     ],
     "notas": "Hasta ahora trabajamos por lotes: juntamos datos, reentrenamos y publicamos. El aprendizaje incremental actualiza el modelo con cada lote nuevo, como el de un día de reclamos, sin reentrenar desde cero. El aprendizaje online es el caso extremo: un ejemplo a la vez. En Conecta, la etiqueta de urgencia llega cuando el técnico cierra el reclamo; un modelo online puede aprender en ese momento, pero también absorbe cualquier ruido o manipulación al instante."},

    {"tipo": "pasos", "titulo": "Gradiente online",
     "subtitulo": "Descenso por gradiente con un ejemplo por vez",
     "pasos": [
         {"titulo": "Predecir", "texto": "Con los pesos w actuales, calcular ŷ para el reclamo x"},
         {"titulo": "Observar", "texto": "Llega la etiqueta y: ¿era urgente o no?"},
         {"titulo": "Gradiente", "texto": "Calcular ∇ℓ(w) con la pérdida de ese solo ejemplo"},
         {"titulo": "Actualizar", "texto": "w ← w − η · ∇ℓ(w) y pasar al siguiente"},
     ],
     "nota": "Con η alto el modelo reacciona rápido pero oscila; con η bajo es estable pero lento.",
     "imagen": "engranajes",
     "alto": 1.5,
     "notas": "El descenso por gradiente estocástico ya lo conocen: en vez de calcular el gradiente con todos los datos, se usa un ejemplo. Online es lo mismo, pero los ejemplos llegan en orden temporal y no se vuelven a ver. La tasa de aprendizaje eta controla cuánto pesa cada ejemplo nuevo: es la perilla entre adaptarse rápido a la tormenta y no reaccionar a cada reclamo raro. Este es el algoritmo detrás de partial_fit en los modelos lineales de scikit-learn."},

    {"tipo": "filas", "titulo": "APIs incrementales",
     "subtitulo": "scikit-learn por lotes chicos, river de a un ejemplo",
     "ancho_etiqueta": 2.8,
     "filas": [
         ["scikit-learn", "SGDClassifier(loss=\"log_loss\").partial_fit(X_lote, y_lote, classes=[0, 1])"],
         ["Primera llamada", "Hay que pasar classes: el modelo todavía no sabe qué clases existen"],
         ["river", "modelo.predict_one(x) y modelo.learn_one(x, y), con x como diccionario"],
         ["Prequential", "Primero predecir y medir, después aprender: cada ejemplo evalúa antes de entrenar"],
     ],
     "notas": "En scikit-learn, los estimadores que soportan aprendizaje incremental tienen el método partial_fit, por ejemplo SGDClassifier o MultinomialNB. En la primera llamada hay que pasar todas las clases posibles, porque un lote puede no tenerlas todas. river está pensado para flujos: cada ejemplo es un diccionario y el modelo tiene learn_one y predict_one. La evaluación prequential, también llamada test-then-train, usa cada ejemplo primero para medir y después para aprender, así nunca se evalúa con datos ya vistos."},

    {"tipo": "metricas", "titulo": "Árboles de Hoeffding", "imagen": "bloques",
     "subtitulo": "Margen ε = √(R² · ln(1/δ) / 2n), con R = 1 y δ = 10⁻⁷, según los ejemplos vistos",
     "items": [
         {"valor": "0,20", "etiqueta": "ε con n = 200 reclamos en la hoja"},
         {"valor": "0,09", "etiqueta": "ε con n = 1.000 reclamos en la hoja"},
         {"valor": "0,04", "etiqueta": "ε con n = 5.000 reclamos en la hoja"},
     ],
     "nota": "Se divide la hoja cuando la mejor variable supera a la segunda en más de ε: más datos, decisión más fina.",
     "notas": "Un árbol de Hoeffding crece mientras llegan los datos, sin guardarlos. En cada hoja acumula estadísticas y se pregunta si ya vio suficientes ejemplos para elegir la variable de división. La cota de Hoeffding responde: con probabilidad 1 menos delta, la media observada está a menos de épsilon de la verdadera. R es el rango de la ganancia de información, que vale 1 con dos clases, y delta 10 a la menos 7 es el valor por defecto en river. Con 1.000 reclamos, si la ganancia de 'reclamos previos' supera a la de 'zona' por más de 0,09, el árbol divide con confianza."},

    {"tipo": "cajas", "titulo": "Olvido catastrófico",
     "subtitulo": "Aprender lo nuevo puede borrar lo que ya se sabía",
     "lado": "der",
     "cajas": [
         {"titulo": "Qué pasa", "items": ["Los pesos se ajustan a lo nuevo y pisan lo viejo",
                                         "Típico de redes entrenadas en secuencia"]},
         {"titulo": "En Conecta", "items": ["Tras la tormenta, olvida el patrón normal",
                                           "Cuando la red se normaliza, vuelve a fallar"]},
         {"titulo": "Cómo mitigarlo", "items": ["Mezclar ejemplos viejos (replay)", "Proteger los pesos importantes",
                                               "Guardar un modelo por contexto"]},
     ],
     "imagen": "cerebro",
     "notas": "El olvido catastrófico aparece sobre todo en redes neuronales: al entrenar en una tarea nueva, el gradiente modifica los mismos pesos que codificaban la anterior. Un modelo de Conecta que aprende en línea durante una semana de tormenta puede olvidar cómo eran los reclamos normales. Las mitigaciones más comunes son guardar una muestra de datos viejos y mezclarlos con los nuevos, penalizar los cambios en los pesos importantes, como hace EWC, o guardar modelos por contexto. Lo dejamos como introducción."},

    {"tipo": "grafico", "titulo": "Tipos de deriva",
     "subtitulo": "Cómo pasa el sistema del concepto A (abajo) al concepto B (arriba) en cada tipo",
     "tipo_grafico": "linea",
     "categorias": [str(i) for i in range(1, 17)],
     "series": {
         "Abrupta": [7] * 8 + [8] * 8,
         "Gradual": [5, 5, 5, 5, 5, 6, 5, 5, 6, 5, 6, 6, 5, 6, 6, 6],
         "Incremental": [3, 3, 3, 3, 3, 3.2, 3.4, 3.6, 3.8, 4, 4, 4, 4, 4, 4, 4],
         "Recurrente": [1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2],
     },
     "eje_x": "Tiempo (semanas)",
     "eje_y": "Concepto activo",
     "y_min": 0, "y_max": 9,
     "comentario": ["Abrupta: la tormenta cambia todo de un día al otro",
                    "Gradual: A y B se alternan; B gana terreno",
                    "Incremental: pasa por conceptos intermedios",
                    "Recurrente: vuelve un concepto ya visto"],
     "notas": "Cada línea es un tipo de deriva, desplazada para que no se superpongan: abajo de cada par está el concepto A y arriba el B. La abrupta es la tormenta: de un día para otro cambia qué reclamos son urgentes. La gradual es el plan de fibra nuevo: al principio pocos clientes lo tienen y se alternan los dos patrones, hasta que domina el nuevo. La incremental es un cambio continuo, como la velocidad contratada promedio que sube mes a mes. La recurrente vuelve a un concepto conocido, como la temporada de tormentas de cada verano."},

    {"tipo": "tabla", "titulo": "Detectores de deriva",
     "subtitulo": "Vigilan una señal, como el error del modelo, y avisan cuando cambia",
     "encabezados": ["Detector", "Qué vigila", "Cuándo avisa"],
     "anchos": [2.3, 4.6, 5.1],
     "filas": [
         ["DDM", "La tasa de error p y su desvío s = √(p(1 − p) / n)",
          "Alerta si p + s ≥ p_min + 2 s_min; deriva si ≥ p_min + 3 s_min"],
         ["ADWIN", "Una ventana de largo adaptativo sobre cualquier señal",
          "Si dos partes de la ventana tienen medias distintas: descarta la vieja"],
         ["Page-Hinkley", "La suma acumulada de desvíos respecto de la media",
          "Si esa suma se aleja de su mínimo más que un umbral λ"],
     ],
     "notas": "Los tres trabajan sobre un flujo de valores, típicamente el error cero o uno de cada predicción. DDM supone que el error se comporta como una binomial y guarda el mejor momento del modelo, cuando p más s fue mínimo; si el error sube dos desvíos, avisa, y con tres declara deriva. ADWIN mantiene una ventana que crece mientras todo es estable y la corta cuando encuentra dos subventanas con medias significativamente distintas. Page-Hinkley acumula desvíos y dispara cuando el acumulado se aleja de su mínimo histórico más que lambda. Los tres están en river.drift."},

    {"tipo": "tarjetas", "titulo": "Ventanas deslizantes",
     "subtitulo": "Con qué datos medimos y reentrenamos cuando el mundo cambia",
     "tarjetas": [
         {"titulo": "Fija", "items": ["Últimos N reclamos o 7 días", "Simple; N es un compromiso"]},
         {"titulo": "Adaptativa", "items": ["Crece si todo está estable", "Se achica ante un cambio"]},
         {"titulo": "Ponderada", "items": ["Pesa más lo reciente", "Olvido gradual con un factor"]},
     ],
     "nota": "Ventana corta: reacciona rápido pero es ruidosa. Ventana larga: es estable pero tarda en enterarse.",
     "imagen": "calendario",
     "notas": "Una ventana deslizante define qué datos son relevantes hoy. Con una ventana fija de 7 días, Conecta reentrenaría solo con reclamos de la última semana: después de la tormenta, en una semana el modelo ya refleja el patrón nuevo, pero con pocos datos. Una ventana adaptativa, como la de ADWIN, ajusta su largo sola. La ponderada no descarta datos, pero les da menos peso cuanto más viejos son. No hay un tamaño correcto universal: depende de qué tan rápido cambia el entorno y de cuánto ruido tiene."},

    {"tipo": "diagrama", "titulo": "La tormenta en Conecta",
     "subtitulo": "Qué hace el sistema cuando detecta la deriva",
     "nodos": [
         {"id": "a", "texto": "Tormenta: cambia el patrón", "x": 0.8, "y": 2.0, "w": 3.0, "h": 1.0, "estilo": "negro"},
         {"id": "b", "texto": "ADWIN detecta más error", "x": 4.8, "y": 2.0, "w": 3.0, "h": 1.0},
         {"id": "c", "texto": "Reentrenar con la ventana reciente", "x": 8.8, "y": 2.0, "w": 3.0, "h": 1.0},
         {"id": "d", "texto": "Validar contra el modelo actual", "x": 8.8, "y": 4.0, "w": 3.0, "h": 1.0, "estilo": "negro"},
         {"id": "e", "texto": "Publicar el nuevo modelo", "x": 8.8, "y": 5.8, "w": 3.0, "h": 1.0, "estilo": "celeste"},
         {"id": "f", "texto": "Mantener y avisar a una persona", "x": 4.8, "y": 4.0, "w": 3.0, "h": 1.0, "estilo": "oscuro"},
         {"id": "g", "texto": ["Deriva recurrente", "Cuando pase la tormenta, guardar el modelo anterior para volver"],
          "x": 0.8, "y": 4.0, "w": 3.2, "h": 2.8, "estilo": "nota"},
     ],
     "flechas": [["a", "b"], ["b", "c"], ["c", "d"], ["d", "e", "mejora"], ["d", "f", "no mejora"]],
     "notas": "Así se aplica todo junto. La tormenta cambia el patrón y el error del modelo sube. ADWIN, que vigila el error, detecta el cambio. El sistema reentrena con la ventana posterior al cambio y valida el candidato contra el modelo actual en datos que ninguno vio. Solo publica si mejora; si no, mantiene el actual y avisa a una persona. Como la tormenta es pasajera, conviene guardar el modelo anterior: cuando vuelva la normalidad, la deriva será recurrente."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Detector de deriva con river",
     "notas": "Pasamos a la práctica: vamos a simular la tormenta y ver si el detector la encuentra. Usamos datos simulados porque así sabemos exactamente cuándo ocurre el cambio. Con eso podemos medir cuánto tarda el detector en avisar."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Simulamos la tormenta y la detectamos en el flujo de reclamos",
     "imagen": "codigo",
     "objetivo": "Detectar una deriva abrupta con ADWIN y comparar un modelo que reacciona con uno que no.",
     "pasos": ["Instalar river: pip install river",
               "Simular 10.000 reclamos con una tormenta en el 5.000",
               "Entrenar un árbol de Hoeffding con evaluación prequential",
               "Vigilar el error con ADWIN y reiniciar el modelo al detectar",
               "Graficar la exactitud móvil con y sin reacción"],
     "herramientas": ["Python", "river", "matplotlib"],
     "notas": "El laboratorio usa datos simulados para que sepamos exactamente cuándo ocurre la deriva y podamos medir el retraso del detector. Antes de la tormenta, un reclamo es urgente sobre todo si el cliente tiene tres o más reclamos previos; después, si es de zona rural. Comparamos dos versiones: una que sigue aprendiendo sin reaccionar y otra que reinicia el árbol cuando ADWIN detecta la deriva. Es la base de la Entrega 5."},

    {"tipo": "codigo", "titulo": "Flujo con deriva simulada",
     "subtitulo": "Un generador que produce un reclamo por vez, como en producción",
     "archivo": "flujo.py",
     "codigo": """import random

def reclamos(n=10_000, cambio=5_000, seed=42):
    \"\"\"Flujo de reclamos de Conecta; en t = cambio llega la tormenta.\"\"\"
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
        yield x, int(rng.random() < p)""",
     "explicacion": ["Cada reclamo es un diccionario", "Antes: importan los reclamos previos",
                     "Después: importa la zona rural", "10 % de ruido en la etiqueta"],
     "notas": "El generador produce los reclamos de a uno, con yield, igual que un flujo real. Las variables son reclamos previos, zona rural, plan de fibra y antigüedad en meses. Hasta el reclamo 5.000 la urgencia depende de los reclamos previos; desde ahí depende de la zona: es una deriva de concepto abrupta, porque cambia la relación entre las variables y la etiqueta, no la distribución de las variables. La probabilidad de 0,9 o 0,1 agrega ruido, así que la mejor exactitud posible ronda el 90 por ciento."},

    {"tipo": "codigo", "titulo": "Prequential con ADWIN",
     "subtitulo": "Predecir, medir, vigilar el error y recién después aprender",
     "archivo": "deriva.py",
     "codigo": """from river import drift, metrics, tree, utils
from flujo import reclamos

modelo = tree.HoeffdingTreeClassifier(grace_period=100)
detector = drift.ADWIN(delta=0.002)
acc = utils.Rolling(metrics.Accuracy, window_size=500)

for t, (x, y) in enumerate(reclamos()):
    y_pred = modelo.predict_one(x)        # 1) predecir
    if y_pred is not None:
        acc.update(y, y_pred)
        detector.update(int(y_pred != y))  # error 0 o 1
        if detector.drift_detected:
            print(f"t={t}: deriva, acc={acc.get():.2f}")
            modelo = tree.HoeffdingTreeClassifier(grace_period=100)
    modelo.learn_one(x, y)                # 2) recién ahí aprender
    if t % 500 == 499:
        print(f"t={t + 1}: acc últimos 500 = {acc.get():.2f}")""",
     "explicacion": ["Exactitud móvil de 500 reclamos", "ADWIN recibe 1 si hubo error",
                     "drift_detected se lee tras update", "Al detectar: árbol nuevo",
                     "Sin reacción: borrar el reinicio"],
     "notas": "Este es el ciclo prequential: para cada reclamo, primero predecimos, actualizamos la exactitud móvil y le pasamos al detector un 1 si hubo error. Después de update, la propiedad drift_detected dice si ADWIN encontró un cambio. En esta corrida detecta la deriva en t igual a 5.088, menos de 100 reclamos después de la tormenta. La reacción más simple es reiniciar el árbol; river también trae HoeffdingAdaptiveTreeClassifier, que reemplaza solo las ramas afectadas. Para la versión sin reacción, comenten la línea del reinicio."},

    {"tipo": "grafico", "titulo": "Resultado del laboratorio",
     "subtitulo": "Exactitud en los últimos 500 reclamos, con la tormenta en el reclamo 5.000",
     "tipo_grafico": "linea",
     "categorias": [f"{i / 2:g}".replace(".", ",") for i in range(1, 21)],
     "series": {
         "Sin reacción": [0.87, 0.9, 0.9, 0.9, 0.87, 0.9, 0.92, 0.87, 0.88, 0.89,
                          0.49, 0.51, 0.5, 0.58, 0.6, 0.6, 0.62, 0.6, 0.71, 0.87],
         "Reinicio con ADWIN": [0.87, 0.9, 0.9, 0.9, 0.87, 0.9, 0.92, 0.87, 0.88, 0.89,
                                0.79, 0.91, 0.9, 0.91, 0.9, 0.92, 0.91, 0.89, 0.88, 0.91],
     },
     "eje_x": "Reclamos procesados (miles)",
     "eje_y": "Exactitud móvil",
     "y_min": 0.4, "y_max": 1.0,
     "comentario": ["ADWIN avisa en t = 5.088", "Sin reacción: cae a 0,49",
                    "Tarda unos 4.500 reclamos en recuperarse", "Con reinicio: 0,91 a los 1.000"],
     "notas": "Estos son los números que produce el código, con la semilla 42. Las dos versiones son idénticas hasta la tormenta. El árbol que no reacciona cae a 0,49 de exactitud y tarda casi todo el resto del flujo en recuperarse, porque su estructura se armó con la variable que ya no importa. El que se reinicia pierde un poco durante los primeros reclamos, mientras el árbol nuevo crece, y a los 1.000 reclamos ya está en 0,91. En Conecta eso es la diferencia entre unos días y varias semanas priorizando mal."},

    {"tipo": "cajas", "titulo": "Hacia la Entrega 5",
     "subtitulo": "Adaptación y cierre: semana 17, 30 % del trabajo práctico",
     "cajas": [
         {"titulo": "Qué tienen que mostrar", "items": ["Datos simulados con una deriva conocida",
                                                       "Un detector que la encuentre y cuándo",
                                                       "Un reentrenamiento que recupere el desempeño"]},
         {"titulo": "Para la semana que viene", "items": ["Simular la deriva de su dominio",
                                                         "Elegir la señal y el detector"]},
     ],
     "imagen": "equipo_bandera",
     "notas": "La Entrega 5 pide detectar deriva sobre datos simulados y armar un ciclo de reentrenamiento siguiendo MAPE-K, que vemos la clase que viene. Lo de hoy es la primera mitad. Cada grupo tiene que pensar qué deriva es realista en su dominio, simularla con un momento de cambio conocido y elegir qué señal vigilar: el error si tienen etiquetas rápidas, o la distribución de las variables o de las predicciones si las etiquetas tardan."},

    {"tipo": "pregunta", "numero": 1, "pregunta": "El modelo empieza a fallar de golpe el día de la tormenta. ¿Qué tipo de deriva es?",
     "imagen": "dudas",
     "opciones": ["Gradual", "Abrupta", "Recurrente", "Incremental"],
     "correcta": 1,
     "notas": "Es abrupta: la relación entre las variables y la urgencia cambia de un día para otro. Sería gradual si los dos patrones se alternaran durante un tiempo, incremental si pasara por estados intermedios y recurrente si volviera a un patrón ya conocido. Cuando la tormenta pase y vuelva el patrón normal, ese segundo cambio sí será recurrente."},

    {"tipo": "pregunta", "numero": 2, "pregunta": "¿Por qué en la evaluación prequential se predice antes de aprender cada ejemplo?",
     "imagen": "quiz",
     "opciones": ["Porque es más rápido de calcular",
                  "Porque river no permite el orden inverso",
                  "Para que cada ejemplo evalúe al modelo antes de entrenarlo",
                  "Para detectar envenenamiento de datos"],
     "correcta": 2,
     "notas": "Si aprendiéramos primero, el modelo ya habría visto la etiqueta que después usamos para medirlo y la exactitud saldría inflada. Prediciendo primero, cada ejemplo funciona como dato de prueba y recién después como dato de entrenamiento, así que la métrica es honesta sin necesidad de separar un conjunto de prueba. river permite llamar a los métodos en cualquier orden, y el orden no tiene relación con el envenenamiento."},

    {"tipo": "cierre", "detalle": "AutoML, agentes autónomos y arquitectura MAPE-K",
     "notas": "La próxima clase vemos cómo automatizar la búsqueda de modelos con Optuna, qué son los agentes autónomos y sus riesgos, y la arquitectura MAPE-K para ordenar el ciclo de autoajuste. En el laboratorio cerramos el lazo sobre el trabajo práctico. Traigan instalado Optuna y el detector de hoy funcionando con sus datos."},
]
