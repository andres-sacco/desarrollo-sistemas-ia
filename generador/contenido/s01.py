ARCHIVO = "DSIA_S01_Sistemas_inteligentes_y_ciclo_de_vida"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Sistemas inteligentes, agentes y ciclo de vida de un proyecto de IA",
     "notas": "Bienvenida a la materia. Hoy vemos qué es un sistema inteligente, cómo se clasifican los agentes y los entornos, y qué ciclo de vida sigue un proyecto de IA real. En el laboratorio dejamos listo el entorno de trabajo que usaremos todo el cuatrimestre."},

    {"tipo": "tarjetas", "titulo": "¿Qué vamos a construir?",
     "subtitulo": "Un sistema de IA completo, de la idea a la producción",
     "tarjetas": [
         {"titulo": "Diseñar", "items": ["Problema y métricas", "Arquitectura y riesgos"]},
         {"titulo": "Construir", "items": ["Conocimiento y reglas", "Modelos de aprendizaje"]},
         {"titulo": "Operar", "items": ["Servicio y MLOps", "Decisión con supervisión"]},
         {"titulo": "Adaptar", "items": ["Evaluación continua", "Detección de deriva"]},
     ],
     "nota": "Cada unidad agrega una pieza al mismo sistema: el del trabajo práctico de cada grupo.",
     "imagen": "rompecabezas",
     "notas": "La materia sigue el ciclo completo de un sistema de IA. No alcanza con entrenar un modelo en un notebook: hay que diseñarlo, combinar conocimiento explícito con aprendizaje, ponerlo en producción, automatizar decisiones con control, evaluarlo y mantenerlo. Cada unidad suma una pieza al trabajo práctico."},

    {"tipo": "tabla", "titulo": "¿Cómo se organiza la materia?",
     "subtitulo": "Siete unidades en 16 semanas, dos parciales y un TP con cinco entregas",
     "encabezados": ["Unidad", "Tema", "Semanas"],
     "anchos": [3.2, 7, 1.7],
     "filas": [
         ["1 · Fundamentos", "Agentes, ciclo de vida, requisitos, métricas y ética", "1"],
         ["2 · Conocimiento", "Reglas, redes bayesianas, grafos de conocimiento y RAG", "2 a 4"],
         ["3 · Aprendizaje", "Pipelines, características, selección de modelos y MLflow", "5"],
         ["4 · Producción", "APIs, contenedores, MLOps y monitoreo", "6"],
         ["5 · Decisión", "Reglas, optimización, refuerzo y humano en el circuito", "8 y 9"],
         ["6 · Evaluación", "Métricas, experimentos, A/B, equidad y LLMs", "10 y 11"],
         ["7 · Adaptación", "Aprendizaje online, deriva, AutoML y MAPE-K", "12"],
     ],
     "notas": "Este es el mapa de la cursada: 16 semanas, del 8 de marzo al 25 de junio. Cuatro clases juntan dos temas, así que son intensas: las de las semanas 1, 5, 6 y 12. El parcial 1, en la semana 7, cubre las unidades 1 a 4, y el parcial 2, en la semana 14, las unidades 5 a 7. El trabajo práctico avanza en paralelo con entregas en las semanas 3, 6, 8, 12 y 13, cada una después de la clase que enseña lo que pide. La semana 13 es la defensa oral, la 15 no tiene clase fija porque absorbe el feriado de nuestro día de cursada, y la 16 queda para el recuperatorio."},

    {"tipo": "metricas", "titulo": "¿Cómo se aprueba?",
     "subtitulo": "La nota final combina la evaluación individual y el trabajo práctico",
     "items": [
         {"valor": "40%", "etiqueta": "Individual: dos parciales, de las unidades 1 a 4 y 5 a 7"},
         {"valor": "60%", "etiqueta": "Trabajo práctico en grupo: cinco entregas y defensa oral"},
         {"valor": "75%", "etiqueta": "Asistencia mínima a los laboratorios"},
         {"valor": "7+", "etiqueta": "En ambas instancias para promocionar sin final"},
     ],
     "nota": "Con notas de 4 a 6,99 en alguna instancia se rinde un final oral.",
     "imagen": "premio",
     "notas": "La evaluación individual vale 40 por ciento y es el promedio de los dos parciales, cada uno con el 50 por ciento. El trabajo práctico vale 60 por ciento. Para aprobar hace falta 4 o más en cada parcial y en el trabajo práctico. Para promocionar, 7 o más en la evaluación individual y en el trabajo práctico. La entrega 5 tiene que estar aprobada. En la semana 16 se puede recuperar uno de los dos parciales y reentregar la entrega 5."},

    {"tipo": "cajas", "titulo": "¿Qué es un sistema inteligente?",
     "subtitulo": "Más que un modelo: un sistema que percibe, decide y actúa",
     "cajas": [
         {"titulo": "Agente", "items": ["Percibe su entorno con sensores", "Actúa sobre él con actuadores",
                                       "Elige acciones según una función de agente"]},
         {"titulo": "Agente racional", "items": ["Elige la acción que maximiza la medida de desempeño esperada",
                                                "Con la información que tiene, no con la que le falta"]},
     ],
     "imagen": "cerebro",
     "notas": "Según Russell y Norvig, un agente es cualquier cosa que percibe su entorno y actúa sobre él. Racional no significa omnisciente: significa que elige la mejor acción esperada con lo que sabe. Un sistema de IA en producción es un agente: recibe datos, decide y produce un efecto en el negocio."},

    {"tipo": "letras", "titulo": "Tipos de agentes",
     "subtitulo": "De menor a mayor capacidad de razonar",
     "imagen": "red_personas",
     "items": [
         {"letra": "R", "titulo": "Reactivo simple", "texto": "Regla condición-acción sobre la percepción actual"},
         {"letra": "M", "titulo": "Basado en modelo", "texto": "Mantiene un estado interno del mundo"},
         {"letra": "O", "titulo": "Basado en objetivos", "texto": "Busca la secuencia de acciones que llega a la meta"},
         {"letra": "U", "titulo": "Basado en utilidad", "texto": "Compara estados según cuánto valen"},
         {"letra": "A", "titulo": "De aprendizaje", "texto": "Mejora su desempeño con la experiencia"},
     ],
     "notas": "Los cinco tipos clásicos. Reactivo: un termostato. Basado en modelo: recuerda lo que no ve ahora. Basado en objetivos: planifica. Basado en utilidad: compara alternativas con una función de valor, como un sistema de recomendación. De aprendizaje: cualquiera de los anteriores con un componente que mejora con datos. En la práctica los sistemas combinan varios."},

    {"tipo": "tabla", "titulo": "Propiedades del entorno",
     "subtitulo": "El entorno condiciona el diseño del agente",
     "encabezados": ["Propiedad", "Opciones", "Ejemplo"],
     "filas": [
         ["Observable", "Total o parcial", "Ajedrez: total · Diagnóstico médico: parcial"],
         ["Determinista", "Determinista o estocástico", "Un parser: determinista · Tránsito: estocástico"],
         ["Episódico", "Episódico o secuencial", "Clasificar imágenes: episódico · Conducir: secuencial"],
         ["Estático", "Estático o dinámico", "Crucigrama: estático · Mercado bursátil: dinámico"],
         ["Discreto", "Discreto o continuo", "Juego de mesa: discreto · Robot: continuo"],
         ["Agentes", "Uno o varios", "Sudoku: uno · Subasta en línea: varios"],
     ],
     "notas": "Estas propiedades nos dicen qué tan difícil es el problema. Un entorno parcialmente observable obliga a mantener estado o razonar con incertidumbre. Uno secuencial obliga a planificar. Uno dinámico, como el comportamiento de clientes, cambia mientras decidimos: ahí aparece la deriva que veremos en la unidad 7."},

    {"tipo": "pasos", "titulo": "CRISP-DM",
     "subtitulo": "El ciclo clásico de un proyecto de datos",
     "pasos": [
         {"titulo": "Negocio", "texto": "Entender el objetivo y el criterio de éxito"},
         {"titulo": "Datos", "texto": "Explorar fuentes, calidad y disponibilidad"},
         {"titulo": "Preparación", "texto": "Limpiar, unir y construir variables"},
         {"titulo": "Modelado", "texto": "Entrenar y comparar modelos candidatos"},
         {"titulo": "Evaluación", "texto": "Contrastar con el objetivo de negocio"},
         {"titulo": "Despliegue", "texto": "Llevar el modelo al uso real"},
     ],
     "nota": "Es iterativo: la evaluación suele devolvernos a entender mejor el negocio o los datos.",
     "imagen": "engranajes",
     "alto": 1.6,
     "notas": "CRISP-DM tiene seis fases y es un ciclo, no una cascada. Muchos proyectos fallan porque saltan directo al modelado sin definir el objetivo de negocio, o porque nunca llegan al despliegue. CRISP-DM termina donde empieza MLOps: en producción."},

    {"tipo": "diagrama", "titulo": "Ciclo de MLOps",
     "subtitulo": "Lo que pasa después del despliegue",
     "nodos": [
         {"id": "d", "texto": "Datos", "x": 0.8, "y": 2.0, "w": 2.3, "h": 0.9},
         {"id": "e", "texto": "Entrenamiento", "x": 4.0, "y": 2.0, "w": 2.3, "h": 0.9},
         {"id": "r", "texto": "Registro del modelo", "x": 7.2, "y": 2.0, "w": 2.3, "h": 0.9},
         {"id": "s", "texto": "Servicio", "x": 10.2, "y": 2.0, "w": 2.3, "h": 0.9},
         {"id": "m", "texto": "Monitoreo", "x": 10.2, "y": 4.3, "w": 2.3, "h": 0.9, "estilo": "negro"},
         {"id": "a", "texto": "¿Deriva o caída de desempeño?", "x": 5.9, "y": 4.3, "w": 3.3, "h": 0.9, "estilo": "negro"},
         {"id": "t", "texto": "Reentrenar", "x": 0.8, "y": 4.3, "w": 2.3, "h": 0.9, "estilo": "celeste"},
     ],
     "flechas": [["d", "e"], ["e", "r"], ["r", "s"], ["s", "m"], ["m", "a"], ["a", "t", "sí"], ["t", "d"]],
     "nota": "En software tradicional el código define el comportamiento; en ML también lo definen los datos.",
     "notas": "MLOps agrega al ciclo la operación continua: versionar datos y modelos, desplegar con CI/CD, monitorear y reentrenar cuando el desempeño cae. Lo vamos a construir en la unidad 4 y a automatizar en la unidad 7."},

    {"tipo": "cajas", "titulo": "Deuda técnica en ML",
     "subtitulo": "El modelo es la parte más chica del sistema",
     "lado": "der",
     "cajas": [
         {"titulo": "Dónde aparece", "items": ["Código de pegamento entre librerías", "Pipelines enredados y frágiles",
                                              "Dependencias de datos no versionadas", "Ciclos de retroalimentación ocultos"]},
         {"titulo": "Cómo la evitamos", "items": ["Pipelines reproducibles y probados", "Versionar código, datos y modelos",
                                                 "Monitorear entradas y salidas"]},
     ],
     "imagen": "riesgo",
     "notas": "El paper de Sculley y otros, de 2015, muestra que en un sistema de ML real el código del modelo es una caja chica rodeada de configuración, recolección de datos, extracción de variables, servicio y monitoreo. La deuda técnica de ML es más silenciosa que la tradicional porque el sistema sigue respondiendo, aunque responda mal."},

    {"tipo": "diagrama", "titulo": "Caso del curso: Conecta",
     "subtitulo": "Un proveedor de internet ficticio que recibe miles de reclamos por día",
     "nodos": [
         {"id": "c", "texto": "Cliente", "x": 0.7, "y": 3.3, "w": 1.9, "h": 0.9, "estilo": "celeste"},
         {"id": "marco", "texto": "Sistema de reclamos", "x": 3.3, "y": 1.75, "w": 6.0, "h": 4.6, "estilo": "marco"},
         {"id": "r", "texto": "Reglas de servicio", "x": 3.7, "y": 2.5, "w": 2.4, "h": 1.2, "estilo": "negro"},
         {"id": "m", "texto": "Modelo de prioridad", "x": 6.5, "y": 2.5, "w": 2.4, "h": 1.2},
         {"id": "k", "texto": "Base de procedimientos", "x": 3.7, "y": 4.4, "w": 2.4, "h": 1.2},
         {"id": "dd", "texto": "Motor de decisión", "x": 6.5, "y": 4.4, "w": 2.4, "h": 1.2, "estilo": "negro"},
         {"id": "o", "texto": "Operador humano", "x": 10.2, "y": 2.4, "w": 2.3, "h": 0.9, "estilo": "oscuro"},
         {"id": "t", "texto": "Técnico en campo", "x": 10.2, "y": 4.6, "w": 2.3, "h": 0.9, "estilo": "oscuro"},
     ],
     "flechas": [["c", "marco"], ["marco", "o", "dudosos"], ["marco", "t", "visitas"]],
     "notas": "Usamos un caso único en las clases para que cada concepto tenga un ejemplo concreto. Conecta es un proveedor de internet ficticio. Recibe reclamos por cortes, lentitud y facturación. El sistema combina reglas de servicio, un modelo que predice la prioridad, una base de procedimientos que consulta un asistente y un motor que decide qué hacer con cada reclamo, escalando a una persona cuando duda. Cada grupo arma su propio caso en el trabajo práctico."},

    {"tipo": "tabla", "titulo": "Conecta como agente",
     "subtitulo": "Aplicamos lo visto al caso del curso",
     "encabezados": ["Elemento", "En Conecta"],
     "filas": [
         ["Percepciones", "Texto del reclamo, historial del cliente, estado de la red"],
         ["Acciones", "Priorizar, responder, abrir visita técnica, escalar a una persona"],
         ["Desempeño", "Tiempo de resolución, reclamos repetidos, satisfacción, costo"],
         ["Entorno", "Parcialmente observable, estocástico, secuencial y dinámico"],
         ["Tipo de agente", "Basado en utilidad con un componente de aprendizaje"],
     ],
     "notas": "Este ejercicio, conocido como descripción PEAS, es el primer paso para diseñar el sistema. Si el entorno es dinámico, sabemos desde el día uno que habrá que monitorear y reentrenar. Si es parcialmente observable, necesitamos razonar con incertidumbre."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Setup del entorno, Git y estructura de proyecto",
     "notas": "Pasamos a la parte práctica."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Dejamos listo el entorno que usaremos toda la cursada",
     "imagen": "computadora",
     "objetivo": "Tener un repositorio reproducible con Python, dependencias fijadas y estructura estándar.",
     "pasos": ["Instalar Python 3.12 y crear un entorno virtual", "Crear el repositorio en Git y clonarlo",
               "Armar la estructura de carpetas del proyecto", "Fijar dependencias en requirements.txt",
               "Primer commit y push, con un README que explique cómo correrlo"],
     "herramientas": ["Python", "Git", "VS Code", "pip"],
     "notas": "El objetivo es que cualquiera pueda clonar el repositorio y correr el proyecto con dos comandos. Esto es el criterio de funcionamiento de todas las entregas del trabajo práctico."},

    {"tipo": "codigo", "titulo": "Estructura del proyecto",
     "subtitulo": "Una convención que usaremos en todas las entregas",
     "archivo": "Terminal",
     "codigo": """python -m venv .venv
source .venv/bin/activate      # Windows: .venv\\Scripts\\activate
pip install pandas scikit-learn mlflow fastapi
pip freeze > requirements.txt

mkdir -p data/raw data/processed notebooks src tests docs models
git init
git add . && git commit -m "Estructura inicial"

# proyecto/
#   data/raw/        datos originales, nunca se editan
#   data/processed/  datos limpios generados por código
#   notebooks/       exploración
#   src/             código del sistema
#   tests/           pruebas automáticas
#   docs/            informes, diagramas y ADR
#   models/          artefactos (fuera de Git)""",
     "explicacion": ["Entorno virtual por proyecto", "Dependencias fijadas para reproducir",
                     "Datos crudos separados de los procesados", "El código vive en src, no en notebooks",
                     "Modelos y datos grandes fuera de Git: .gitignore"],
     "notas": "Recomendamos esta estructura, parecida a Cookiecutter Data Science. La regla de oro: los datos crudos no se editan a mano, todo dato procesado se genera con código. Agreguen data y models al .gitignore; más adelante versionamos datos con DVC."},

    {"tipo": "pregunta", "numero": 1, "pregunta": "¿Qué tipo de agente es un filtro de spam que se reentrena cada semana?",
     "imagen": "pensando",
     "opciones": ["Reactivo simple", "Basado en objetivos", "De aprendizaje", "No es un agente"],
     "correcta": 2,
     "notas": "Es un agente de aprendizaje: su componente de desempeño clasifica correos y su componente de aprendizaje lo mejora con las nuevas etiquetas. Si nunca se reentrenara, sería esencialmente reactivo."},

    {"tipo": "cierre", "detalle": "Definición del problema, requisitos, métricas de negocio, ética y regulación",
     "notas": "La próxima clase definimos el problema: cuándo conviene usar IA, qué requisitos tiene y cómo medimos el éxito. Traigan pensadas dos o tres ideas de dominio para el trabajo práctico."},
]
