ARCHIVO = "DSIA_S04_Razonamiento_bajo_incertidumbre"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Razonamiento bajo incertidumbre y redes bayesianas",
     "notas": "La clase pasada razonamos con reglas que suponen certeza. Hoy aceptamos que el mundo es incierto: un "
              "reclamo de corte no siempre significa una falla de red. Vemos la regla de Bayes, las redes bayesianas y "
              "cómo hacer inferencia exacta y aproximada. Cerramos con factores de certeza y lógica difusa, y en el "
              "laboratorio armamos una red con pgmpy."},

    {"tipo": "tarjetas", "titulo": "Objetivos de la clase",
     "subtitulo": "Razonar con probabilidades sobre el caso Conecta",
     "tarjetas": [
         {"titulo": "Bayes", "items": ["Regla de Bayes", "Actualizar con evidencia"]},
         {"titulo": "Redes", "items": ["Redes bayesianas", "Independencia condicional"]},
         {"titulo": "Inferencia", "items": ["Exacta: enumeración y eliminación", "Aproximada: muestreo"]},
         {"titulo": "Alternativas", "items": ["Factores de certeza", "Lógica difusa"]},
     ],
     "nota": "Laboratorio: una red bayesiana de Conecta con pgmpy, verificada a mano.",
     "imagen": "salto",
     "notas": "Estos son los cuatro bloques de hoy. Lo central es la red bayesiana: cómo se arma, qué supuestos hace y "
              "cómo se consulta. Los factores de certeza y la lógica difusa son una introducción, para que sepan que "
              "existen y cuándo se usan. Todo el cálculo de la clase lo vamos a repetir con código en el laboratorio."},

    {"tipo": "cajas", "titulo": "¿Por qué incertidumbre?",
     "subtitulo": "Las reglas de la clase pasada suponen que todo es verdadero o falso",
     "cajas": [
         {"titulo": "Las reglas fallan", "items": ["Un reclamo de corte no siempre es falla",
                                                  "El módem puede estar desenchufado",
                                                  "Los sensores de red también fallan"]},
         {"titulo": "Fuentes de incertidumbre", "items": ["Información parcial del entorno",
                                                         "Mediciones con ruido",
                                                         "Excepciones imposibles de listar"]},
     ],
     "imagen": "dudas",
     "notas": "En Conecta, la regla si hay reclamo de corte entonces hay falla de red se equivoca seguido: a veces el "
              "cliente tiene el módem apagado o un problema en su casa. Podríamos agregar excepciones, pero nunca "
              "terminaríamos de listarlas. En vez de decir verdadero o falso, vamos a asignar un grado de creencia y "
              "actualizarlo cuando llega evidencia. La herramienta más sólida para eso es la probabilidad."},

    {"tipo": "filas", "titulo": "Repaso de probabilidad",
     "subtitulo": "Cinco fórmulas que alcanzan para toda la clase",
     "filas": [
         ["Condicional", "P(A | B) = P(A, B) / P(B)"],
         ["Producto", "P(A, B) = P(A | B) · P(B)"],
         ["Marginalizar", "P(A) = Σ P(A, b), sumando sobre todos los valores de b"],
         ["Independencia", "P(A, B) = P(A) · P(B): saber B no cambia A"],
         ["Bayes", "P(H | E) = P(E | H) · P(H) / P(E)"],
     ],
     "ancho_etiqueta": 2.5,
     "notas": "La probabilidad condicional es la probabilidad de A cuando ya sabemos B. La regla del producto la da vuelta "
              "y la marginalización nos deja eliminar variables que no observamos, sumando sobre todos sus valores. "
              "La regla de Bayes sale de escribir la regla del producto de las dos formas posibles. Con H como hipótesis "
              "y E como evidencia, nos dice cómo pasar de P(E | H), que es fácil de estimar, a P(H | E), que es lo que "
              "queremos saber."},

    {"tipo": "metricas", "titulo": "Bayes en Conecta",
     "subtitulo": "¿Hay falla de red en la zona si un cliente reporta un corte?",
     "items": [
         {"valor": "2%", "etiqueta": "P(F): falla de red en la zona, antes de mirar reclamos"},
         {"valor": "90%", "etiqueta": "P(C | F): alguien reporta corte si hay falla"},
         {"valor": "5%", "etiqueta": "P(C | ¬F): se reporta corte sin falla de red"},
         {"valor": "26,9%", "etiqueta": "P(F | C): falla de red dado el reporte"},
     ],
     "nota": "P(F | C) = 0,90 · 0,02 / (0,90 · 0,02 + 0,05 · 0,98) = 0,018 / 0,067 ≈ 0,269",
     "notas": "Hagamos la cuenta. El numerador es 0,90 por 0,02, que da 0,018. El denominador es la probabilidad total de "
              "un reporte de corte: 0,018 más 0,05 por 0,98, que es 0,049; en total 0,067. Dividiendo, 0,269. Aunque "
              "el reporte es muy probable cuando hay falla, la falla es rara, y la mayoría de los reportes vienen de "
              "problemas en el domicilio. Es el mismo fenómeno de los falsos positivos en un test médico."},

    {"tipo": "diagrama", "titulo": "Una red bayesiana",
     "subtitulo": "Un grafo dirigido sin ciclos y una tabla de probabilidades por nodo",
     "nodos": [
         {"id": "L", "texto": "Lluvia (L)", "x": 0.65, "y": 1.9, "w": 3.5, "h": 0.9},
         {"id": "F", "texto": "Falla de red (F)", "x": 4.95, "y": 1.9, "w": 3.5, "h": 0.9},
         {"id": "C", "texto": "Corte reportado (C)", "x": 9.25, "y": 1.9, "w": 3.5, "h": 0.9},
         {"id": "tl", "texto": ["P(L = sí) = 0,20"], "x": 0.65, "y": 3.05, "w": 3.5, "h": 1.3, "estilo": "nota"},
         {"id": "tf", "texto": ["P(F = sí | L = sí) = 0,10", "P(F = sí | L = no) = 0,02"],
          "x": 4.95, "y": 3.05, "w": 3.5, "h": 1.3, "estilo": "nota"},
         {"id": "tc", "texto": ["P(C = sí | F = sí) = 0,90", "P(C = sí | F = no) = 0,05"],
          "x": 9.25, "y": 3.05, "w": 3.5, "h": 1.3, "estilo": "nota"},
         {"id": "j", "texto": "P(L, F, C) = P(L) · P(F | L) · P(C | F)", "x": 0.65, "y": 4.75, "w": 12.1,
          "h": 1.0, "estilo": "negro", "size": 22},
     ],
     "flechas": [["L", "F"], ["F", "C"]],
     "nota": "Con 5 números describimos la distribución conjunta de las 8 combinaciones de L, F y C.",
     "notas": "Cada nodo es una variable y cada flecha una dependencia directa, idealmente causal: la lluvia aumenta las "
              "fallas y las fallas generan reportes de corte. Cada nodo guarda su probabilidad dada la de sus padres. "
              "La distribución conjunta es el producto de esas tablas. Con tres variables binarias la conjunta completa "
              "necesita 7 números; la red usa 5. Con cien variables, la diferencia es entre algo imposible y algo "
              "manejable."},

    {"tipo": "diagrama", "titulo": "Independencia condicional",
     "subtitulo": "Tres estructuras que explican cuándo la evidencia se propaga",
     "nodos": [
         {"id": "h1", "texto": "Cadena", "x": 0.7, "y": 1.75, "w": 3.6, "h": 0.5, "estilo": "nota"},
         {"id": "h2", "texto": "Causa común", "x": 4.85, "y": 1.75, "w": 3.6, "h": 0.5, "estilo": "nota"},
         {"id": "h3", "texto": "Colisionador", "x": 9.0, "y": 1.75, "w": 3.6, "h": 0.5, "estilo": "nota"},
         {"id": "a1", "texto": "Lluvia", "x": 1.4, "y": 2.45, "w": 2.2, "h": 0.65},
         {"id": "a2", "texto": "Falla", "x": 1.4, "y": 3.45, "w": 2.2, "h": 0.65, "estilo": "oscuro"},
         {"id": "a3", "texto": "Corte", "x": 1.4, "y": 4.45, "w": 2.2, "h": 0.65},
         {"id": "b1", "texto": "Falla", "x": 5.55, "y": 2.45, "w": 2.2, "h": 0.65, "estilo": "oscuro"},
         {"id": "b2", "texto": "Corte", "x": 4.85, "y": 4.45, "w": 1.6, "h": 0.65},
         {"id": "b3", "texto": "Lentitud", "x": 6.85, "y": 4.45, "w": 1.6, "h": 0.65},
         {"id": "c1", "texto": "Lluvia", "x": 9.0, "y": 2.45, "w": 1.6, "h": 0.65},
         {"id": "c2", "texto": "Obra vial", "x": 11.0, "y": 2.45, "w": 1.6, "h": 0.65},
         {"id": "c3", "texto": "Falla", "x": 9.7, "y": 4.45, "w": 2.2, "h": 0.65, "estilo": "oscuro"},
         {"id": "t1", "texto": "Dada Falla, Corte no depende de Lluvia", "x": 0.7, "y": 5.4, "w": 3.6, "h": 0.9,
          "estilo": "negro"},
         {"id": "t2", "texto": "Dada Falla, Corte no depende de Lentitud", "x": 4.85, "y": 5.4, "w": 3.6, "h": 0.9,
          "estilo": "negro"},
         {"id": "t3", "texto": "Independientes, pero dependen dada Falla", "x": 9.0, "y": 5.4, "w": 3.6, "h": 0.9,
          "estilo": "negro"},
     ],
     "flechas": [["a1", "a2"], ["a2", "a3"], ["b1", "b2"], ["b1", "b3"], ["c1", "c3"], ["c2", "c3"]],
     "nota": "Observar el nodo del medio corta el camino; en el colisionador, lo abre.",
     "notas": "En la cadena, si ya sabemos que hay falla, saber que llovió no agrega nada sobre el corte. En la causa común, "
              "corte y lentitud están correlacionados porque los produce la misma falla, pero dada la falla son "
              "independientes. El colisionador es el caso contraintuitivo: lluvia y obra vial son independientes, pero si "
              "sabemos que hubo falla y además que hubo obra, la lluvia se vuelve menos probable. Eso se llama explicar "
              "por descarte, y es lo que permite a la red razonar sobre causas."},

    {"tipo": "tabla", "titulo": "Inferencia por enumeración",
     "subtitulo": "P(Falla | Corte = sí): sumamos la conjunta sobre lo que no observamos",
     "encabezados": ["Lluvia", "Falla", "P(L) · P(F | L) · P(C = sí | F)", "Valor"],
     "anchos": [1.8, 1.8, 6.0, 2.3],
     "filas": [
         ["sí", "sí", "0,20 · 0,10 · 0,90", "0,0180"],
         ["no", "sí", "0,80 · 0,02 · 0,90", "0,0144"],
         ["sí", "no", "0,20 · 0,90 · 0,05", "0,0090"],
         ["no", "no", "0,80 · 0,98 · 0,05", "0,0392"],
         ["Total", "—", "P(C = sí): suma de las cuatro filas", "0,0806"],
         ["Resultado", "sí", "(0,0180 + 0,0144) / 0,0806", "0,402"],
     ],
     "notas": "Para cada combinación de las variables ocultas, Lluvia y Falla, multiplicamos las tres tablas con Corte fijado "
              "en sí. Las dos filas con falla suman 0,0324; las cuatro filas suman 0,0806, que es la probabilidad de un "
              "reporte de corte. Dividiendo, la probabilidad de falla dado el corte es 0,402. Es más alta que el 26,9 "
              "por ciento de antes porque ahora la falla a priori es 3,6 por ciento: la lluvia la hace más probable. "
              "El problema de la enumeración es que crece exponencialmente con la cantidad de variables."},

    {"tipo": "pasos", "titulo": "Eliminación de variables",
     "subtitulo": "La misma respuesta, sumando cada variable una sola vez",
     "pasos": [
         {"titulo": "Factores", "texto": "P(L), P(F | L) y P(C = sí | F) con la evidencia fija"},
         {"titulo": "Sumar L", "texto": "τ(F) = Σ P(L) · P(F | L), sobre L: 0,036 y 0,964"},
         {"titulo": "Multiplicar", "texto": "τ(F) · P(C = sí | F) = 0,0324 y 0,0482"},
         {"titulo": "Normalizar", "texto": "Dividir por 0,0806: 0,402 y 0,598"},
     ],
     "alto": 1.5,
     "nota": "En redes grandes, el orden en que se eliminan las variables decide el costo.",
     "imagen": "engranajes",
     "notas": "La eliminación de variables evita repetir cuentas. Primero sumamos Lluvia y obtenemos un factor que solo "
              "depende de Falla: 0,2 por 0,1 más 0,8 por 0,02 da 0,036 para falla sí, y el complemento 0,964 para falla no. "
              "Lo multiplicamos por la probabilidad del corte observado: 0,0324 y 0,0482. Normalizamos y obtenemos 0,402, "
              "igual que antes. Es el algoritmo que usa pgmpy en la clase VariableElimination."},

    {"tipo": "grafico", "titulo": "Inferencia por muestreo",
     "subtitulo": "Muestreo por rechazo: la estimación converge al valor exacto",
     "tipo_grafico": "linea",
     "categorias": ["100", "300", "1.000", "3.000", "10.000", "30.000", "100.000"],
     "series": {"Estimación por rechazo": [0.667, 0.458, 0.377, 0.484, 0.381, 0.415, 0.404],
                "Valor exacto": [0.402] * 7},
     "eje_x": "Escenarios generados", "eje_y": "P(Falla | Corte)", "y_min": 0.2, "y_max": 0.8,
     "comentario": ["Generamos escenarios de padres a hijos",
                    "Descartamos los que no tienen corte",
                    "Solo el 8% de las muestras sirve",
                    "Con 100.000 el error es de 0,002"],
     "notas": "Cuando la red es muy grande para la inferencia exacta, simulamos. Generamos escenarios siguiendo la red: "
              "sorteamos la lluvia, después la falla según la lluvia, después el corte según la falla. Nos quedamos con "
              "los escenarios donde hubo corte y contamos en cuántos hubo falla. Como el corte ocurre en el 8 por ciento "
              "de los casos, descartamos casi todo: con 100 escenarios solo quedan 6. Por eso existen variantes más "
              "eficientes, como la ponderación por verosimilitud y el muestreo de Gibbs. Estos números salen del "
              "código del laboratorio."},

    {"tipo": "cajas", "titulo": "Factores de certeza",
     "subtitulo": "Una alternativa histórica de los sistemas expertos",
     "lado": "der",
     "cajas": [
         {"titulo": "Qué son", "items": ["Creencia en una conclusión, de −1 a 1",
                                        "Cada regla lleva su factor",
                                        "Nacieron con el sistema MYCIN"]},
         {"titulo": "Cómo se combinan", "items": ["Dos a favor: CF1 + CF2 · (1 − CF1)",
                                                 "0,6 y 0,5 dan 0,8",
                                                 "Simples, pero sin base probabilística"]},
     ],
     "imagen": "verdadero_falso",
     "notas": "Los factores de certeza se inventaron para MYCIN, un sistema experto médico de los años setenta. En Conecta: "
              "la regla módem bien y sin servicio implica falla externa tiene factor 0,6, y la regla vecinos sin servicio "
              "implica falla externa tiene 0,5. Si se cumplen las dos, la creencia combinada es 0,6 más 0,5 por 0,4, que "
              "da 0,8. Es fácil de explicar a un experto, pero puede dar resultados inconsistentes cuando las reglas no "
              "son independientes; por eso hoy se prefieren las redes bayesianas."},

    {"tipo": "grafico", "titulo": "Lógica difusa",
     "subtitulo": "¿Qué tan lenta es una conexión? Grados de pertenencia en lugar de un umbral",
     "tipo_grafico": "dispersion",
     "series": {"Lento": [(0, 1), (30, 1), (60, 0), (90, 0), (100, 0)],
                "Aceptable": [(0, 0), (30, 0), (60, 1), (90, 0), (100, 0)],
                "Bueno": [(0, 0), (30, 0), (60, 0), (90, 1), (100, 1)]},
     "eje_x": "Velocidad medida (% de la contratada)", "eje_y": "Grado de pertenencia",
     "x_min": 0, "x_max": 100, "y_min": 0, "y_max": 1,
     "comentario": ["A 45%: lento 0,5 y aceptable 0,5",
                    "No hay un salto en un umbral",
                    "SI lento ENTONCES prioridad media",
                    "Al final se desdifusa a un número"],
     "notas": "La lógica difusa modela conceptos vagos. Un cliente con el 45 por ciento de la velocidad contratada no es "
              "lento o no lento: es lento en grado 0,5 y aceptable en grado 0,5. Las reglas se escriben con estos "
              "conceptos y se activan en la medida en que se cumplen. Ojo: el grado de pertenencia no es una probabilidad; "
              "mide qué tan bien encaja un valor en un concepto, no qué tan probable es un evento."},

    {"tipo": "tabla", "titulo": "¿Qué enfoque usar?",
     "subtitulo": "Cada herramienta responde a un tipo distinto de incertidumbre",
     "encabezados": ["Enfoque", "Qué representa", "En Conecta"],
     "anchos": [3.0, 4.4, 4.5],
     "filas": [
         ["Reglas clásicas", "Conocimiento cierto: verdadero o falso", "Política ante un corte masivo"],
         ["Redes bayesianas", "Probabilidad de hechos inciertos", "¿Hay falla de red dados los reclamos?"],
         ["Factores de certeza", "Confianza de un experto en sus reglas", "Heurísticas de los técnicos"],
         ["Lógica difusa", "Grado en que se cumple un concepto vago", "¿Qué tan lenta es la conexión?"],
     ],
     "notas": "No compiten: responden preguntas distintas. Si la pregunta es qué tan probable es que algo haya pasado, la "
              "herramienta es la red bayesiana. Si es en qué grado un valor cumple un concepto, lógica difusa. Los factores "
              "de certeza aparecen sobre todo en sistemas heredados. En el trabajo práctico pueden elegir reglas o una red "
              "bayesiana como componente de conocimiento."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Red bayesiana con pgmpy",
     "notas": "Pasamos al laboratorio. Vamos a construir la red de la clase y comprobar que pgmpy da los mismos números "
              "que calculamos a mano. Tengan a mano la tabla de enumeración para comparar."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "La red Lluvia → Falla de red → Corte reportado en código",
     "imagen": "computadora",
     "objetivo": "Modelar la red de Conecta con pgmpy y verificar la inferencia a mano y por muestreo.",
     "pasos": ["Instalar pgmpy en el entorno del proyecto",
               "Definir la estructura y las tablas",
               "Consultar con eliminación de variables",
               "Comparar con el cálculo a mano",
               "Estimar por muestreo y ver la convergencia"],
     "herramientas": ["Python", "pgmpy", "NumPy"],
     "notas": "Instalen pgmpy con pip dentro del entorno virtual. En las versiones recientes la clase se llama "
              "DiscreteBayesianNetwork; en versiones anteriores se llamaba BayesianNetwork, así que si ven un error de "
              "importación revisen la versión instalada. El objetivo no es solo que corra: es que puedan justificar cada "
              "número que imprime."},

    {"tipo": "codigo", "titulo": "La red en pgmpy",
     "subtitulo": "Estructura y tablas de probabilidad condicional",
     "archivo": "red_conecta.py",
     "codigo": r'''from pgmpy.models import DiscreteBayesianNetwork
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
print(red.check_model())            # True si las tablas son válidas''',
     "explicacion": ["Cada arista va de padre a hijo",
                     "Filas: estados del nodo",
                     "Columnas: estados del padre",
                     "Cada columna suma 1",
                     "check_model valida todo"],
     "notas": "La estructura se declara con la lista de aristas. Cada TabularCPD tiene una fila por estado de la variable y "
              "una columna por combinación de estados de los padres, en el orden de state_names. Por eso la columna de "
              "Lluvia igual a sí en la tabla de Falla es 0,90 y 0,10. El error más común es trasponer la tabla: "
              "check_model detecta columnas que no suman 1, pero no detecta si pusieron los números en el lugar equivocado."},

    {"tipo": "codigo", "titulo": "Consultas a la red",
     "subtitulo": "Eliminación de variables con distintas evidencias",
     "archivo": "red_conecta.py (continuación)",
     "codigo": r'''from pgmpy.inference import VariableElimination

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
# P(Lluvia=si | {'Corte': 'si'}) = 0.335''',
     "explicacion": ["query devuelve una distribución",
                     "get_value extrae un estado",
                     "Con lluvia, la falla sube a 0,667",
                     "Inferencia hacia la causa: 0,335"],
     "notas": "La primera consulta reproduce el 0,402 de la enumeración. La segunda agrega que llovió: la falla pasa a "
              "0,667, porque la lluvia aumenta su probabilidad a priori. La tercera razona del efecto a la causa: si hay "
              "un corte, la probabilidad de que haya llovido sube del 20 al 33,5 por ciento. Así la red razona en las dos "
              "direcciones, algo que una regla SI ENTONCES no hace."},

    {"tipo": "metricas", "titulo": "¿Coincide con la cuenta?",
     "subtitulo": "Los tres resultados de pgmpy, verificados a mano",
     "items": [
         {"valor": "0,402", "etiqueta": "P(F | C) = 0,0324 / 0,0806"},
         {"valor": "0,667", "etiqueta": "P(F | C, L) = 0,090 / 0,135"},
         {"valor": "0,335", "etiqueta": "P(L | C) = 0,0270 / 0,0806"},
     ],
     "imagen": "lapiz",
     "notas": "Verifiquemos las dos consultas nuevas. Con lluvia, la falla vale 0,10 y el corte vale 0,90 por 0,10 más 0,05 "
              "por 0,90, o sea 0,09 más 0,045, que da 0,135; entonces la falla dado el corte es 0,09 sobre 0,135, igual a "
              "0,667. Para la lluvia: 0,20 por 0,135 da 0,027, y dividido por 0,0806 da 0,335. Si el código y la cuenta no "
              "coinciden, casi siempre hay una tabla traspuesta."},

    {"tipo": "codigo", "titulo": "Muestreo por rechazo",
     "subtitulo": "Inferencia aproximada con NumPy, sin librerías de grafos",
     "archivo": "muestreo.py",
     "codigo": r'''import numpy as np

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

# n=100,000  aceptadas= 8,151  P(Falla | Corte) ≈ 0.404''',
     "explicacion": ["np.where elige la fila de la tabla",
                     "falla[corte]: solo muestras con corte",
                     "Son los datos del gráfico",
                     "Probá con otras semillas"],
     "notas": "Cada línea de muestrear sortea una variable condicionada en sus padres, con np.where para elegir la "
              "probabilidad que corresponde. El filtro falla[corte] es el rechazo: nos quedamos solo con las muestras "
              "compatibles con la evidencia. Estos son exactamente los números del gráfico de la teoría. Cambien la semilla "
              "y vean cómo las estimaciones con pocas muestras saltan mucho más que las de cien mil."},

    {"tipo": "tarjetas", "titulo": "Avance del TP",
     "subtitulo": "Devolución de la Entrega 1 y primer paso hacia la Entrega 2",
     "tarjetas": [
         {"titulo": "Entrega 1", "items": ["Leé las correcciones", "Ajustá métricas y C4"]},
         {"titulo": "Entrega 2, semana 6", "items": ["Componente de conocimiento", "Pipeline y modelos en MLflow"]},
         {"titulo": "Esta semana", "items": ["Esbozar una red de 3 a 5 nodos", "Estimar sus tablas con datos"]},
     ],
     "nota": "Si tu dominio tiene causas inciertas, una red bayesiana puede ser tu componente de conocimiento.",
     "imagen": "escritorio",
     "notas": "Esta semana reciben la devolución de la Entrega 1; incorporen las correcciones en el repositorio, porque la "
              "Entrega 2 se apoya en ella. Para el componente de conocimiento pueden elegir las reglas de la clase pasada "
              "o una red bayesiana. Si eligen la red, dibujen de 3 a 5 nodos con sus flechas causales y estimen las tablas "
              "contando frecuencias en sus datos; pgmpy también tiene estimadores para eso."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Con P(F) = 2%, P(C | F) = 90% y P(C | ¬F) = 5%, ¿cuánto vale P(F | C)?",
     "imagen": "pensando",
     "opciones": ["90%", "Cerca de 27%", "2%", "95%"],
     "correcta": 1,
     "notas": "Por la regla de Bayes: 0,90 por 0,02 es 0,018, y la probabilidad total del corte es 0,018 más 0,05 por 0,98, "
              "o sea 0,067. Dividiendo, 0,269. El 90 por ciento es P(C | F), la probabilidad invertida: confundirlas es "
              "el error más común. El 2 por ciento ignora la evidencia y el 95 por ciento no sale de ninguna cuenta."},

    {"tipo": "cierre", "detalle": "Grafos de conocimiento, arquitecturas híbridas y RAG",
     "notas": "La próxima clase cerramos la unidad 2. Vamos a llevar la red semántica a un grafo de conocimiento con "
              "consultas SPARQL y Cypher, y a combinar conocimiento con modelos: reglas más aprendizaje y recuperación "
              "aumentada con un LLM para el asistente de Conecta. Si pueden, consigan acceso a alguna API de LLM o instalen un modelo local antes de la clase."},
]
