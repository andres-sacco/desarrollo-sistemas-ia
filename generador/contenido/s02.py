ARCHIVO = "DSIA_S02_Problema_requisitos_metricas_y_etica"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Definición del problema, requisitos, métricas e IA responsable",
     "notas": "Hoy pasamos de la idea al diseño. Vamos a definir bien el problema, decidir si conviene usar IA, "
              "escribir requisitos y métricas, esbozar la arquitectura y revisar los riesgos éticos y legales. "
              "En el laboratorio aplicamos todo a Conecta y calculamos métricas sobre datos simulados. "
              "Es la base de la Entrega 1 del trabajo práctico, que vence la semana que viene."},

    {"tipo": "tarjetas", "titulo": "Objetivos de la clase",
     "subtitulo": "Lo que tiene que quedar claro antes de escribir una línea de código",
     "tarjetas": [
         {"titulo": "Problema", "items": ["Definirlo con precisión", "Decidir si conviene IA"]},
         {"titulo": "Requisitos", "items": ["Funcionales y no funcionales", "Métricas de negocio y técnicas"]},
         {"titulo": "Arquitectura", "items": ["Componentes y patrones", "Diagramas C4 y ADR"]},
         {"titulo": "Ética", "items": ["Sesgos y privacidad", "Ley 25.326 y AI Act"]},
     ],
     "nota": "Laboratorio: analizamos el caso Conecta y definimos sus métricas.",
     "imagen": "estrategia",
     "notas": "Estos cuatro bloques son exactamente lo que pide la Entrega 1. Primero el problema y si la IA "
              "es la herramienta adecuada. Después los requisitos y cómo medimos el éxito. Luego una "
              "arquitectura que cumpla esos requisitos. Por último, los riesgos para las personas y el marco legal."},

    {"tipo": "filas", "titulo": "¿Qué problema resolvemos?",
     "subtitulo": "Una definición en cinco respuestas, aplicada a Conecta",
     "filas": [
         ["Situación", "Miles de reclamos por día; los críticos esperan en la misma cola que el resto"],
         ["Decisión", "Qué prioridad recibe cada reclamo y quién lo atiende"],
         ["Usuarios", "Operadores del centro de atención y sus supervisores"],
         ["Éxito", "Que los reclamos críticos se atiendan en menos de 4 horas"],
         ["Restricciones", "Sin sumar personal, con datos personales protegidos"],
     ],
     "ancho_etiqueta": 2.4,
     "notas": "Un problema bien definido nombra la decisión que queremos mejorar, no la técnica. "
              "En Conecta no decimos quiero un modelo de lenguaje: decimos quiero que los cortes graves no "
              "esperen detrás de una consulta de facturación. Fíjense que el éxito se expresa en términos del "
              "negocio y que las restricciones aparecen desde el principio. Si no pueden completar estas cinco "
              "filas, todavía no tienen un problema, tienen un tema."},

    {"tipo": "cajas", "titulo": "¿Conviene usar IA?",
     "subtitulo": "La IA es una herramienta más, no el punto de partida",
     "lado": "der",
     "cajas": [
         {"titulo": "Conviene si", "items": ["La regla exacta es difícil de escribir",
                                            "Hay datos con el resultado esperado",
                                            "Un error se detecta y se corrige",
                                            "El volumen supera el trabajo manual"]},
         {"titulo": "No conviene si", "items": ["Una regla simple resuelve el caso",
                                               "Un error es inaceptable o inexplicable",
                                               "No hay datos o no son confiables"]},
     ],
     "imagen": "si_no",
     "notas": "En Conecta, detectar una factura duplicada es una regla: mismo cliente, mismo período, dos cargos. "
              "No hace falta un modelo. En cambio, estimar la urgencia a partir del texto libre del reclamo y del "
              "historial del cliente es difícil de escribir como regla y tenemos miles de casos ya resueltos. "
              "Ahí sí conviene aprender de los datos. Muchas veces la mejor solución combina las dos cosas."},

    {"tipo": "metricas", "titulo": "¿De dónde partimos?",
     "subtitulo": "La línea base de Conecta antes de construir nada",
     "items": [
         {"valor": "8.000", "etiqueta": "Reclamos por día en promedio"},
         {"valor": "5%", "etiqueta": "Son críticos: cortes que afectan a muchos clientes"},
         {"valor": "11 h", "etiqueta": "Espera media de un reclamo crítico hoy"},
         {"valor": "30%", "etiqueta": "Clientes que vuelven a reclamar en 7 días"},
     ],
     "imagen": "tableros",
     "notas": "Los datos de Conecta son ficticios, pero el ejercicio es real: antes de diseñar, medimos cómo "
              "funciona hoy el proceso. Sin línea base no podemos decir si el sistema mejoró algo. "
              "El dato clave es que solo el 5 por ciento de los reclamos son críticos: eso va a condicionar "
              "las métricas técnicas, como vamos a ver en dos diapositivas."},

    {"tipo": "tabla", "titulo": "Requisitos de Conecta",
     "subtitulo": "Qué hace el sistema y con qué condiciones lo hace",
     "encabezados": ["Requisito", "Tipo", "En Conecta"],
     "anchos": [2.2, 2.3, 7.4],
     "filas": [
         ["Priorizar", "Funcional", "Asignar prioridad alta, media o baja a cada reclamo"],
         ["Sugerir", "Funcional", "Proponer al operador el procedimiento según la falla"],
         ["Escalar", "Funcional", "Derivar a una persona los casos dudosos"],
         ["Latencia", "No funcional", "Responder en menos de 300 ms en el 95% de los casos"],
         ["Costo", "No funcional", "Menos de USD 0,01 por reclamo procesado"],
         ["Privacidad", "No funcional", "No enviar datos personales a servicios externos"],
     ],
     "notas": "Los requisitos funcionales dicen qué hace el sistema. Los no funcionales dicen con qué condiciones: "
              "latencia, costo, disponibilidad, privacidad, explicabilidad. Un requisito no funcional útil tiene un "
              "número y una forma de medirlo; rápido no sirve, 300 milisegundos en el percentil 95 sí. "
              "Estos requisitos descartan opciones: por ejemplo, la privacidad limita qué datos podemos mandar a un "
              "LLM de terceros."},

    {"tipo": "diagrama", "titulo": "Métricas encadenadas",
     "subtitulo": "La métrica técnica importa en la medida en que mueve la de negocio",
     "nodos": [
         {"id": "e1", "texto": "Técnica", "x": 0.7, "y": 1.75, "w": 2.6, "h": 0.5, "estilo": "nota"},
         {"id": "e2", "texto": "Operativa", "x": 3.8, "y": 1.75, "w": 2.6, "h": 0.5, "estilo": "nota"},
         {"id": "e3", "texto": "Cliente", "x": 6.9, "y": 1.75, "w": 2.6, "h": 0.5, "estilo": "nota"},
         {"id": "e4", "texto": "Negocio", "x": 10.0, "y": 1.75, "w": 2.6, "h": 0.5, "estilo": "nota"},
         {"id": "a", "texto": "Recall de reclamos críticos", "x": 0.7, "y": 2.45, "w": 2.6, "h": 1.3},
         {"id": "b", "texto": "Críticos atendidos en menos de 4 h", "x": 3.8, "y": 2.45, "w": 2.6, "h": 1.3},
         {"id": "c", "texto": "Horas sin servicio por cliente", "x": 6.9, "y": 2.45, "w": 2.6, "h": 1.3},
         {"id": "d", "texto": "Bajas de clientes por mes", "x": 10.0, "y": 2.45, "w": 2.6, "h": 1.3,
          "estilo": "oscuro"},
         {"id": "g1", "texto": ["Resguardo", "Escalamientos a personas ≤ 15%"],
          "x": 0.7, "y": 4.4, "w": 5.7, "h": 1.4, "estilo": "negro"},
         {"id": "g2", "texto": ["Resguardo", "Latencia p95 < 300 ms y costo acotado"],
          "x": 6.9, "y": 4.4, "w": 5.7, "h": 1.4, "estilo": "negro"},
     ],
     "flechas": [["a", "b"], ["b", "c"], ["c", "d"]],
     "nota": "Optimizamos la métrica técnica, pero el éxito lo juzga la de negocio.",
     "notas": "Las métricas técnicas miden el modelo: recall, precisión, F1, latencia. Las de negocio miden el "
              "efecto: horas sin servicio, bajas de clientes, costo por reclamo. En Conecta, un mejor recall de "
              "críticos debería aumentar los críticos atendidos a tiempo, bajar las horas sin servicio y, al final, "
              "las bajas. Las métricas de resguardo son las que no pueden empeorar mientras mejoramos la principal: "
              "si el modelo escala todo a una persona, el recall sube pero el costo explota."},

    {"tipo": "grafico", "titulo": "La accuracy engaña",
     "subtitulo": "Con 5% de reclamos críticos, no detectar ninguno da 95% de accuracy",
     "tipo_grafico": "barras",
     "categorias": ["Nunca predice crítico", "Modelo B"],
     "series": {"Accuracy (%)": [95, 91], "Recall de críticos (%)": [0, 80]},
     "eje_y": "Porcentaje", "y_min": 0, "y_max": 100,
     "comentario": ["1.000 reclamos, 50 críticos",
                    "La base acierta 950 y no detecta ninguno",
                    "B detecta 40 de 50 y marca 80 normales de más",
                    "Elegí la métrica según el costo del error"],
     "notas": "Hagamos la cuenta. De 1.000 reclamos, 50 son críticos. Un modelo que dice siempre no crítico acierta "
              "950: 95 por ciento de accuracy y recall cero. El modelo B detecta 40 de los 50 críticos, recall 80 por "
              "ciento, y se equivoca en 80 normales; acierta 40 más 870, es decir 910, y su accuracy baja a 91 por "
              "ciento. Para Conecta, B es mucho mejor, aunque su accuracy sea menor. Con clases desbalanceadas, "
              "miramos recall, precisión y el costo de cada error."},

    {"tipo": "tabla", "titulo": "Patrones de arquitectura",
     "subtitulo": "Cómo y cuándo el sistema produce sus predicciones",
     "encabezados": ["Patrón", "Cómo funciona", "En Conecta"],
     "anchos": [2.9, 4.3, 4.7],
     "filas": [
         ["Lote", "Predice por tandas programadas", "Informe diario de zonas con más reclamos"],
         ["En línea", "Predice al llegar cada pedido", "Prioridad de cada reclamo al ingresar"],
         ["Streaming", "Procesa un flujo continuo de eventos", "Alerta por picos de reclamos en un barrio"],
         ["Reglas + modelo", "Las reglas acotan lo que decide el modelo", "Corte masivo conocido: regla; resto: modelo"],
         ["Humano en el circuito", "Escala a una persona lo incierto", "Confianza menor a 0,6: decide un operador"],
     ],
     "notas": "Los componentes de cualquier sistema de IA son datos, modelo, servicio y monitoreo; lo que cambia es "
              "cómo se conectan. El requisito de latencia de Conecta nos obliga a predecir en línea, pero el informe "
              "de zonas puede ir en lote, que es más barato. Los dos últimos patrones combinan el modelo con reglas "
              "y con personas, y son los que vamos a usar en Conecta. La unidad 4 profundiza los patrones de despliegue."},

    {"tipo": "letras", "titulo": "El modelo C4",
     "subtitulo": "Cuatro niveles de zoom para documentar la arquitectura",
     "imagen": "bloques",
     "items": [
         {"letra": "C1", "titulo": "Contexto", "texto": "El sistema, sus usuarios y los sistemas externos"},
         {"letra": "C2", "titulo": "Contenedores", "texto": "Aplicaciones, servicios y bases de datos desplegables"},
         {"letra": "C3", "titulo": "Componentes", "texto": "Los módulos dentro de cada contenedor"},
         {"letra": "C4", "titulo": "Código", "texto": "Clases y funciones; casi nunca se dibuja"},
     ],
     "notas": "C4 es una propuesta de Simon Brown para dibujar arquitecturas con pocos elementos y un nivel de zoom "
              "por diagrama. El nivel de contexto se lo podemos mostrar a cualquiera, incluso a alguien del negocio. "
              "El de contenedores muestra qué se despliega por separado y cómo se comunican las partes. Para la "
              "Entrega 1 pedimos al menos los niveles 1 y 2."},

    {"tipo": "diagrama", "titulo": "C4 nivel 2 en Conecta",
     "subtitulo": "Contenedores del sistema de reclamos y sus vecinos",
     "nodos": [
         {"id": "cl", "texto": "Cliente", "x": 0.7, "y": 2.35, "w": 2.0, "h": 0.9, "estilo": "oscuro"},
         {"id": "op", "texto": "Operador", "x": 0.7, "y": 3.75, "w": 2.0, "h": 0.9, "estilo": "oscuro"},
         {"id": "marco", "texto": "Sistema de reclamos de Conecta", "x": 3.3, "y": 1.7, "w": 6.45, "h": 4.7,
          "estilo": "marco"},
         {"id": "a1", "texto": "App web y chat", "x": 3.6, "y": 2.35, "w": 2.7, "h": 0.9},
         {"id": "b1", "texto": "API de reclamos", "x": 6.75, "y": 2.35, "w": 2.7, "h": 0.9},
         {"id": "a2", "texto": "Asistente RAG", "x": 3.6, "y": 3.75, "w": 2.7, "h": 0.9},
         {"id": "b2", "texto": "Servicio de prioridad", "x": 6.75, "y": 3.75, "w": 2.7, "h": 0.9},
         {"id": "a3", "texto": "Base de procedimientos", "x": 3.6, "y": 5.15, "w": 2.7, "h": 0.9,
          "estilo": "celeste"},
         {"id": "b3", "texto": "Base de reclamos", "x": 6.75, "y": 5.15, "w": 2.7, "h": 0.9, "estilo": "celeste"},
         {"id": "crm", "texto": "CRM y facturación", "x": 10.3, "y": 2.35, "w": 2.3, "h": 0.9, "estilo": "negro"},
         {"id": "red", "texto": "Monitoreo de red", "x": 10.3, "y": 3.75, "w": 2.3, "h": 0.9, "estilo": "negro"},
     ],
     "flechas": [["cl", "a1"], ["op", "a2"], ["a1", "b1"], ["a1", "a2"], ["a2", "a3"], ["b1", "b2"],
                 ["b2", "b3"], ["b1", "crm"], ["b2", "red"]],
     "nota": "Azul: servicios propios · Celeste: datos · Negro: sistemas externos de Conecta",
     "notas": "Este es el nivel de contenedores. El cliente reclama por la app o el chat; la API registra el reclamo, "
              "consulta el CRM y pide la prioridad al servicio del modelo, que usa el historial y el estado de la red. "
              "El operador consulta al asistente, que busca en la base de procedimientos. Cada caja se despliega y "
              "escala por separado. Este diagrama es el que tienen que entregar para su propio sistema."},

    {"tipo": "filas", "titulo": "Un ADR de Conecta",
     "subtitulo": "Registro de decisión de arquitectura: corto, fechado y versionado en el repositorio",
     "filas": [
         ["Título", "ADR-003: la prioridad se calcula en línea con un servicio propio"],
         ["Contexto", "Los críticos esperan 11 h; hoy se clasifican a mano en lote cada 2 horas"],
         ["Decisión", "Servir el modelo detrás de una API interna con p95 menor a 300 ms"],
         ["Alternativas", "Lote cada 15 min: más barato y más lento · LLM externo: costo y privacidad"],
         ["Consecuencias", "Hay que monitorear latencia y deriva; sumamos un contenedor"],
         ["Estado", "Aceptada · reemplaza al ADR-001"],
     ],
     "ancho_etiqueta": 2.4,
     "notas": "Un ADR documenta una decisión importante: el contexto, lo que decidimos, las alternativas que "
              "descartamos y sus consecuencias. Se guarda en docs del repositorio, numerado, y no se borra: si la "
              "decisión cambia, se escribe un ADR nuevo que reemplaza al anterior. Dentro de seis meses, cuando "
              "alguien pregunte por qué no usamos un LLM externo para priorizar, la respuesta está acá."},

    {"tipo": "cajas", "titulo": "Sesgos y privacidad",
     "subtitulo": "Dos riesgos que aparecen en cualquier sistema con datos de personas",
     "cajas": [
         {"titulo": "Sesgos", "items": ["Los datos repiten decisiones del pasado",
                                       "Quien reclama menos parece menos urgente",
                                       "Medí el desempeño por zona y grupo"]},
         {"titulo": "Privacidad · Ley 25.326", "items": ["Usá los datos solo para la finalidad declarada",
                                                         "Respetá acceso, rectificación y supresión",
                                                         "Minimizá y seudonimizá antes de entrenar"]},
     ],
     "imagen": "seguridad",
     "notas": "Sesgo en Conecta: si en algunos barrios los clientes reclaman menos por la app, el modelo puede aprender "
              "que sus reclamos son menos urgentes y atenderlos más tarde. Lo detectamos midiendo el recall por zona, "
              "no solo el global. Privacidad: en Argentina rige la Ley 25.326 de Protección de los Datos Personales, "
              "con la Agencia de Acceso a la Información Pública como autoridad de control. Exige consentimiento, "
              "finalidad, seguridad y los derechos de acceso, rectificación y supresión del titular."},

    {"tipo": "tabla", "titulo": "AI Act: niveles de riesgo",
     "subtitulo": "Reglamento europeo de 2024; un marco de referencia para diseñar",
     "encabezados": ["Nivel", "Qué exige", "Ejemplos"],
     "anchos": [2.4, 4.9, 4.6],
     "filas": [
         ["Inaceptable", "Prohibido", "Puntuación social, manipulación que causa daño"],
         ["Alto", "Gestión de riesgos, datos de calidad, registro y supervisión humana",
          "Selección de personal, evaluación crediticia"],
         ["Limitado", "Transparencia: avisar que es una IA", "Chatbots, contenido generado"],
         ["Mínimo", "Sin obligaciones específicas", "Filtros de spam, videojuegos"],
         ["Conecta", "Avisar que el chat es una IA; documentar y supervisar igual",
          "Asistente: limitado · Prioridad: mínimo"],
     ],
     "notas": "El AI Act de la Unión Europea, Reglamento 2024/1689, clasifica los sistemas por el riesgo de su uso, "
              "no por la técnica. Se aplica de forma gradual y obliga a quien opera en Europa; en Argentina lo usamos "
              "como referencia. El asistente de Conecta que conversa con clientes entra en riesgo limitado: debe "
              "avisar que es una IA. La priorización de reclamos sería de riesgo mínimo, pero igual conviene documentar "
              "y supervisar, y la Ley 25.326 se aplica de todos modos."},

    {"tipo": "tabla", "titulo": "AI Act: cuándo se aplica",
     "subtitulo": "Obligaciones escalonadas; el Digital Omnibus de 2026 postergó las de alto riesgo",
     "encabezados": ["Desde", "Qué se aplica"],
     "anchos": [2.6, 9.3],
     "filas": [
         ["Febrero 2025", "Prácticas prohibidas y alfabetización en IA del personal"],
         ["Agosto 2025", "Obligaciones de los modelos de propósito general, como los LLM"],
         ["Agosto 2026", "Transparencia: avisar que se habla con una IA y marcar el contenido generado"],
         ["Diciembre 2027", "Alto riesgo del anexo III: empleo, educación, crédito, servicios esenciales"],
         ["Agosto 2028", "Alto riesgo en productos regulados: dispositivos médicos, máquinas"],
         ["Argentina", "Ley 25.326, con la Agencia de Acceso a la Información Pública como autoridad"],
     ],
     "notas": "El reglamento entró en vigor en agosto de 2024, pero sus obligaciones llegan por etapas. Las prohibiciones "
              "rigen desde febrero de 2025 y las de los modelos de propósito general, desde agosto de 2025. Las de "
              "transparencia, que alcanzan al chat de Conecta, rigen desde agosto de 2026. Las de alto riesgo estaban "
              "previstas para agosto de 2026, pero el paquete de simplificación llamado Digital Omnibus, aprobado en 2026, "
              "las pasó a diciembre de 2027 para los usos del anexo III y a agosto de 2028 para los productos regulados. "
              "Antes de dar esta clase, confirmen las fechas en el sitio oficial de la Comisión Europea, porque el "
              "calendario cambió más de una vez. En Argentina no hay una ley específica de IA vigente: se aplica la Ley "
              "25.326 de protección de datos personales, cuya autoridad de control es la Agencia de Acceso a la "
              "Información Pública."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Análisis de un caso real y definición de métricas",
     "notas": "Pasamos a la parte práctica. Vamos a convertir la definición de Conecta en métricas que se pueden "
              "calcular con código. Formen los grupos del trabajo práctico."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Del problema de Conecta a métricas que se pueden calcular",
     "imagen": "lupa_datos",
     "objetivo": "Definir métricas de negocio y técnicas para Conecta y calcularlas sobre datos simulados.",
     "pasos": ["Completar la definición del problema en cinco filas",
               "Elegir dos métricas de negocio y dos técnicas",
               "Calcular resolución media y reclamos repetidos",
               "Comparar accuracy y recall de una regla simple",
               "Repetir el análisis con el dominio del grupo"],
     "herramientas": ["Python", "pandas", "scikit-learn", "Git"],
     "notas": "Trabajen en el repositorio del grupo, en una carpeta notebooks o src. Los datos son simulados para que "
              "el código corra en cualquier máquina. La segunda mitad del laboratorio es la más importante: repetir el "
              "ejercicio con el dominio que eligieron para el trabajo práctico, porque eso va directo a la Entrega 1."},

    {"tipo": "codigo", "titulo": "Métricas de negocio",
     "subtitulo": "Tiempo de resolución y reclamos repetidos sobre datos simulados",
     "archivo": "metricas_negocio.py",
     "codigo": r'''import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 1000
df = pd.DataFrame({
    "cliente": rng.integers(1, 2000, n),
    "fecha": pd.Timestamp("2026-03-01")
             + pd.to_timedelta(rng.integers(0, 30 * 24, n), unit="h"),
    "horas_resolucion": rng.gamma(2.0, 12.0, n),
})
df = df.sort_values(["cliente", "fecha"])

# Repetido: el mismo cliente vuelve a reclamar dentro de 7 días
siguiente = df.groupby("cliente")["fecha"].shift(-1)
df["repetido"] = (siguiente - df["fecha"]) <= pd.Timedelta(days=7)

print("Resolución media (h):", round(df["horas_resolucion"].mean(), 1))
print("Resolución p90 (h):",
      round(df["horas_resolucion"].quantile(0.9), 1))
print(f"Reclamos repetidos a 7 días: {df['repetido'].mean():.1%}")''',
     "explicacion": ["Mil reclamos simulados en 30 días",
                     "La media esconde la cola: mirá también el p90",
                     "shift(-1) trae el reclamo siguiente del cliente",
                     "Cada métrica con definición escrita"],
     "notas": "Simulamos mil reclamos con tiempos de resolución de distribución gamma, que tiene cola larga como los "
              "tiempos reales. Por eso informamos la media y el percentil 90: un promedio de 24 horas puede esconder "
              "reclamos de dos días. La métrica de repetidos necesita una definición precisa: acá es el mismo cliente "
              "que vuelve a reclamar dentro de los 7 días. Escriban esa definición en el informe, no solo el código."},

    {"tipo": "codigo", "titulo": "Métricas técnicas",
     "subtitulo": "Una línea base trivial contra una regla simple",
     "archivo": "metricas_tecnicas.py",
     "codigo": r'''import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score

rng = np.random.default_rng(0)
n = 1000
y = (rng.random(n) < 0.05).astype(int)       # 1 = crítico (~5 %)

# Línea base: nunca predice "crítico"
base = np.zeros(n, dtype=int)
# Regla simple: detecta 80 % de los críticos, marca 8 % de los demás
regla = np.where(y == 1, rng.random(n) < 0.80, rng.random(n) < 0.08)
regla = regla.astype(int)

for nombre, pred in [("Base", base), ("Regla", regla)]:
    acc = accuracy_score(y, pred)
    rec = recall_score(y, pred, zero_division=0)
    pre = precision_score(y, pred, zero_division=0)
    print(f"{nombre:6} accuracy={acc:.2f}  recall={rec:.2f}  "
          f"precision={pre:.2f}")''',
     "explicacion": ["Base: accuracy 0,95 y recall 0",
                     "Regla: accuracy 0,92 y recall 0,84",
                     "Precisión 0,35: muchas falsas alarmas",
                     "Siempre compará contra una línea base"],
     "notas": "Al correrlo, la línea base da accuracy 0,95 con recall cero, y la regla da accuracy 0,92 con recall 0,84 "
              "y precisión 0,35. Es el mismo fenómeno de la diapositiva del gráfico, ahora con código. La precisión "
              "baja significa que de cada tres reclamos marcados como críticos, dos no lo son: eso tiene un costo "
              "operativo. Elegir entre recall y precisión es una decisión de negocio que vamos a formalizar en la unidad 5."},

    {"tipo": "tarjetas", "titulo": "Entrega 1 del TP",
     "subtitulo": "Propuesta y diseño · semana 3 · 10% del trabajo práctico",
     "tarjetas": [
         {"titulo": "Problema", "items": ["Definición y usuarios", "Por qué IA", "Datos disponibles"]},
         {"titulo": "Requisitos", "items": ["Funcionales y no funcionales", "Métricas de negocio y técnicas"]},
         {"titulo": "Arquitectura", "items": ["C4 niveles 1 y 2", "Al menos un ADR"]},
         {"titulo": "Riesgos", "items": ["Sesgos y privacidad", "Nivel de riesgo y mitigación"]},
     ],
     "nota": "Informe de 4 a 6 páginas y repositorio creado con los aportes de todo el grupo.",
     "imagen": "escritor",
     "notas": "La Entrega 1 vence la semana que viene. Es un informe de 4 a 6 páginas con el problema, los requisitos, "
              "las métricas de negocio y técnicas, los datos disponibles, la arquitectura con diagrama C4 y los riesgos "
              "éticos. El repositorio tiene que estar creado y con commits de todos los integrantes. En esta entrega "
              "también aprobamos el dominio de cada grupo, así que elijan uno con datos públicos accesibles."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Un modelo marca todos los reclamos como no críticos y logra 95% de accuracy. ¿Qué pasa?",
     "imagen": "pensando",
     "opciones": ["Es un buen modelo para producción", "Su recall de críticos es cero",
                  "Su precisión de críticos es 95%", "Tiene fuga de datos"],
     "correcta": 1,
     "notas": "La respuesta es que su recall de críticos es cero: no detecta ninguno de los reclamos que más importan. "
              "La accuracy es alta solo porque el 95 por ciento de los reclamos son no críticos. La precisión ni siquiera "
              "está definida porque nunca predice la clase positiva. No hay fuga de datos: el problema es la métrica elegida."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "Según el AI Act, ¿qué exige el chat de Conecta que conversa con clientes?",
     "imagen": "quiz",
     "opciones": ["Está prohibido", "Todos los requisitos de alto riesgo",
                  "Avisar que el usuario habla con una IA", "Nada en absoluto"],
     "correcta": 2,
     "notas": "Un chatbot de atención es un caso típico de riesgo limitado: la obligación principal es de transparencia, "
              "avisar que la persona interactúa con una IA. No es una práctica prohibida ni está en la lista de alto "
              "riesgo, como sí lo estaría un sistema que decide créditos o contrataciones. Igual, por la Ley 25.326, "
              "Conecta tiene que proteger los datos personales que pasan por el chat."},

    {"tipo": "cierre", "detalle": "Representación del conocimiento: lógica, reglas, ontologías y sistemas expertos",
     "notas": "La próxima clase entregan la Entrega 1 y empezamos la unidad 2. Vamos a ver cómo representar conocimiento "
              "explícito con lógica, reglas y ontologías, y vamos a programar un motor de reglas para Conecta. Traigan la Entrega 1 lista para subir al comienzo de la clase."},
]
