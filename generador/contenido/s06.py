ARCHIVO = "DSIA_S06_Pipelines_e_ingenieria_de_caracteristicas"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Pipelines de datos e ingeniería de características",
     "notas": "Arrancamos la unidad 3, aprendizaje automático aplicado. Hoy repasamos los tipos de aprendizaje y el compromiso entre sesgo y varianza, y después nos metemos en lo que más errores produce en la práctica: cómo preparar los datos sin filtrar información del futuro. En el laboratorio armamos el pipeline de Conecta con scikit-learn y medimos cuánto engaña una fuga de datos."},

    {"tipo": "tarjetas", "titulo": "¿Qué vamos a ver hoy?",
     "subtitulo": "Del repaso conceptual al pipeline que usaremos en el TP",
     "tarjetas": [
         {"titulo": "Repaso", "items": ["Tipos de aprendizaje", "Sesgo y varianza"]},
         {"titulo": "Pipelines", "items": ["Limpiar, imputar", "Codificar, escalar"]},
         {"titulo": "Fuga de datos", "items": ["Cómo aparece", "Cómo evitarla"]},
         {"titulo": "Características", "items": ["Construir y seleccionar", "Embeddings de texto"]},
     ],
     "nota": "Todo se aplica a Conecta: predecir si un reclamo es urgente.",
     "imagen": "estrategia",
     "notas": "La clase tiene cuatro bloques. Primero un repaso corto para tener vocabulario común. Después los pipelines de datos y la fuga de datos, que es el error más caro y más frecuente en proyectos reales y uno de los criterios de corrección del TP. Cerramos con ingeniería de características. Todo el tiempo usamos el modelo de prioridad de Conecta, que recibe un reclamo y predice si es urgente."},

    {"tipo": "tabla", "titulo": "Tres formas de aprender",
     "subtitulo": "Se distinguen por la señal que guía el aprendizaje",
     "encabezados": ["Tipo", "Qué aprende", "En Conecta"],
     "anchos": [2.6, 4.6, 4.7],
     "filas": [
         ["Supervisado", "Una función de x a y con ejemplos etiquetados",
          "Predecir si un reclamo es urgente con reclamos ya resueltos"],
         ["No supervisado", "Estructura en los datos, sin etiquetas",
          "Agrupar reclamos parecidos para descubrir problemas nuevos"],
         ["Por refuerzo", "Una política que maximiza la recompensa acumulada",
          "Aprender cuándo escalar a una persona (unidad 5)"],
         ["Autosupervisado", "Predice partes ocultas del propio dato",
          "Embeddings preentrenados para el texto del reclamo"],
     ],
     "notas": "En supervisado tenemos pares de entrada y etiqueta: para Conecta, reclamos históricos con la prioridad que les asignó un operador. En no supervisado no hay etiqueta: podemos agrupar textos de reclamos y descubrir, por ejemplo, un grupo nuevo de quejas por un router defectuoso. En refuerzo el agente actúa, recibe una recompensa y aprende una política; lo veremos en la unidad 5. El autosupervisado fabrica la etiqueta a partir del propio dato, por ejemplo predecir una palabra tapada; así se preentrenan los modelos de lenguaje y los embeddings que usaremos para el texto. Hoy y la clase que viene trabajamos con aprendizaje supervisado."},

    {"tipo": "grafico", "titulo": "Sesgo y varianza",
     "subtitulo": "Error de entrenamiento y de validación según la complejidad del modelo",
     "tipo_grafico": "linea",
     "categorias": ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
     "series": {
         "Entrenamiento": [30, 25, 21, 18, 15, 12, 9, 6, 4, 2],
         "Validación": [32, 27, 23.5, 21.5, 21, 21.5, 23, 25, 27, 29],
     },
     "eje_x": "Profundidad máxima del árbol",
     "eje_y": "Error (%)",
     "y_min": 0, "y_max": 35,
     "comentario": ["Izquierda: sesgo alto, los dos errores son altos",
                    "Derecha: varianza alta, la brecha crece",
                    "Elegimos el mínimo de validación: profundidad 5",
                    "Curvas ilustrativas, no de un caso real"],
     "notas": "El sesgo es el error por suponer un modelo demasiado simple; la varianza, el error por ser demasiado sensible a la muestra de entrenamiento. Al aumentar la profundidad de un árbol de decisión, el error de entrenamiento baja siempre, pero el de validación baja hasta un punto y después sube. A la izquierda el modelo subajusta: no captura ni los datos que ve. A la derecha sobreajusta: memoriza el entrenamiento. La complejidad se elige mirando validación, nunca entrenamiento."},

    {"tipo": "cajas", "titulo": "¿Cómo se diagnostica?",
     "subtitulo": "La brecha entre entrenamiento y validación dice qué hacer",
     "cajas": [
         {"titulo": "Sesgo alto: subajuste", "items": ["Los dos errores son altos",
                                                    "Más variables o mejores variables",
                                                    "Un modelo más flexible"]},
         {"titulo": "Varianza alta: sobreajuste", "items": ["Entrenamiento bajo, validación alta",
                                                         "Más datos o regularización",
                                                         "Un modelo más simple"]},
     ],
     "imagen": "lupa_datos",
     "notas": "Si en Conecta entrenamos una regresión logística y da 25 por ciento de error en entrenamiento y 26 en validación, el problema es sesgo: agregar datos no va a ayudar, hay que mejorar las variables o usar un modelo más flexible. Si un bosque da 1 por ciento en entrenamiento y 22 en validación, el problema es varianza: conviene regularizar, limitar la profundidad o conseguir más reclamos etiquetados. La curva de aprendizaje, el error en función de la cantidad de datos, ayuda a distinguir los dos casos."},

    {"tipo": "pasos", "titulo": "Un pipeline de datos",
     "subtitulo": "La misma secuencia se aplica al entrenar y al predecir",
     "pasos": [
         {"titulo": "Limpieza", "texto": "Duplicados, tipos, valores imposibles"},
         {"titulo": "Imputación", "texto": "Completar faltantes con mediana o moda"},
         {"titulo": "Codificación", "texto": "Categorías a números: one-hot"},
         {"titulo": "Escalado", "texto": "Variables numéricas en escala comparable"},
         {"titulo": "Modelo", "texto": "Recibe una matriz lista para entrenar"},
     ],
     "nota": "Si el servicio prepara los datos distinto que el entrenamiento, el modelo falla en silencio.",
     "imagen": "bloques",
     "alto": 1.5,
     "notas": "Un pipeline encadena las transformaciones y el modelo en un solo objeto. En Conecta, la limpieza elimina reclamos duplicados y antigüedades negativas; la imputación completa la zona cuando falta; la codificación convierte el tipo de reclamo en columnas binarias; el escalado pone la antigüedad y los reclamos previos en escalas comparables, algo que importa para la regresión logística y no para los árboles. Lo más importante es que el mismo objeto se usa al entrenar y al predecir: así evitamos la diferencia entre entrenamiento y servicio, conocida como training-serving skew."},

    {"tipo": "cajas", "titulo": "¿Qué es la fuga de datos?",
     "subtitulo": "Información que el modelo no tendría al momento de predecir",
     "lado": "der",
     "cajas": [
         {"titulo": "Qué pasa", "items": ["El entrenamiento ve datos de prueba",
                                         "O usa variables del futuro",
                                         "La métrica sale optimista"]},
         {"titulo": "Por qué es grave", "items": ["Se elige el modelo equivocado",
                                                 "En producción rinde mucho peor",
                                                 "No da ningún error visible"]},
     ],
     "imagen": "riesgo",
     "notas": "Hay fuga de datos cuando, durante el entrenamiento o la validación, el modelo accede a información que no va a tener cuando prediga en producción. El síntoma típico es una métrica demasiado buena. El problema es que nada falla: el código corre, la métrica es alta y recién en producción el desempeño cae. Por eso la fuga es uno de los criterios de corrección del TP y un ejercicio del parcial."},

    {"tipo": "letras", "titulo": "Fugas típicas en Conecta",
     "subtitulo": "Cuatro formas de filtrar información sin darse cuenta",
     "imagen": "busqueda",
     "items": [
         {"letra": "F", "titulo": "Variables del futuro", "texto": "Horas de resolución o técnico asignado"},
         {"letra": "E", "titulo": "Estadísticas globales", "texto": "Imputar o escalar antes de partir"},
         {"letra": "T", "titulo": "Orden temporal", "texto": "Partición aleatoria que mezcla meses"},
         {"letra": "D", "titulo": "Duplicados", "texto": "El mismo cliente en entrenamiento y prueba"},
     ],
     "notas": "Primero, variables del futuro: las horas que tardó en resolverse el reclamo o el técnico asignado se conocen después de priorizar, así que no pueden ser entradas. Segundo, estadísticas globales: si calculamos la mediana o la media con todo el conjunto, el entrenamiento ve información de prueba. Tercero, el orden temporal: si entrenamos con reclamos de junio y validamos con los de marzo, el modelo ya vio el futuro, por ejemplo un corte masivo. Cuarto, duplicados o grupos: el mismo cliente que reclama cinco veces puede quedar a ambos lados de la partición; GroupKFold lo evita."},

    {"tipo": "pasos", "titulo": "¿Cómo se evita?",
     "subtitulo": "Cinco reglas que aplicamos en todos los experimentos",
     "pasos": [
         {"titulo": "Partir primero", "texto": "Separar la prueba antes de explorar"},
         {"titulo": "Ajustar con train", "texto": "fit solo con entrenamiento; transform en prueba"},
         {"titulo": "Pipeline", "texto": "Las transformaciones viajan dentro de cada fold"},
         {"titulo": "Respetar el tiempo", "texto": "Validar con datos posteriores al entrenamiento"},
         {"titulo": "Revisar variables", "texto": "¿Existe este dato al momento de predecir?"},
     ],
     "nota": "La pregunta clave: ¿el sistema tendría este dato en el instante de la predicción?",
     "imagen": "seguridad",
     "alto": 1.6,
     "notas": "La primera regla es separar el conjunto de prueba antes de cualquier exploración. La segunda: las transformaciones aprenden sus parámetros, como medianas, medias o categorías, solo del entrenamiento, y después se aplican tal cual a la prueba. La tercera es meter todo en un Pipeline, porque así cross_val_score reajusta las transformaciones en cada fold. La cuarta, si los datos tienen tiempo, como los reclamos de Conecta, validar con datos posteriores. La quinta es revisar cada variable con el equipo de negocio y preguntar cuándo se conoce."},

    {"tipo": "diagrama", "titulo": "Pipeline y ColumnTransformer",
     "subtitulo": "Cada grupo de columnas tiene su propia transformación",
     "nodos": [
         {"id": "p", "texto": "Pipeline", "x": 0.7, "y": 1.65, "w": 12.0, "h": 4.75, "estilo": "marco"},
         {"id": "ct", "texto": "ColumnTransformer", "x": 0.95, "y": 2.15, "w": 8.4, "h": 4.05, "estilo": "marco"},
         {"id": "n", "texto": "Numéricas: antigüedad, reclamos previos", "x": 1.15, "y": 2.7, "w": 2.7, "h": 0.95, "estilo": "celeste", "size": 14},
         {"id": "n1", "texto": "SimpleImputer (mediana)", "x": 4.2, "y": 2.7, "w": 2.3, "h": 0.95, "size": 14},
         {"id": "n2", "texto": "StandardScaler", "x": 6.85, "y": 2.7, "w": 2.3, "h": 0.95, "size": 14},
         {"id": "c", "texto": "Categóricas: tipo, plan, zona", "x": 1.15, "y": 3.85, "w": 2.7, "h": 0.95, "estilo": "celeste", "size": 14},
         {"id": "c1", "texto": "SimpleImputer (más frecuente)", "x": 4.2, "y": 3.85, "w": 2.3, "h": 0.95, "size": 14},
         {"id": "c2", "texto": "OneHotEncoder", "x": 6.85, "y": 3.85, "w": 2.3, "h": 0.95, "size": 14},
         {"id": "t", "texto": "Texto del reclamo", "x": 1.15, "y": 5.0, "w": 2.7, "h": 0.95, "estilo": "celeste", "size": 14},
         {"id": "t1", "texto": "TfidfVectorizer", "x": 4.2, "y": 5.0, "w": 4.95, "h": 0.95, "size": 14},
         {"id": "m", "texto": "Modelo: regresión logística", "x": 10.0, "y": 3.6, "w": 2.45, "h": 1.2, "estilo": "negro"},
     ],
     "flechas": [["n", "n1"], ["n1", "n2"], ["c", "c1"], ["c1", "c2"], ["t", "t1"], ["ct", "m"]],
     "nota": "fit aprende medianas, categorías y vocabulario solo del entrenamiento de cada fold.",
     "notas": "ColumnTransformer aplica una transformación distinta a cada grupo de columnas y concatena los resultados. Las numéricas se imputan con la mediana y se escalan; las categóricas se imputan con la categoría más frecuente y se codifican con one-hot, con handle_unknown igual a ignore para que una zona nueva no rompa el servicio. El texto del reclamo pasa por TfidfVectorizer; ojo, a ese transformador se le pasa el nombre de la columna como texto y no como lista. Todo queda dentro de un Pipeline junto al modelo, y ese único objeto es el que validamos, guardamos y desplegamos."},

    {"tipo": "diagrama", "titulo": "Validación temporal",
     "subtitulo": "Cada fold entrena con el pasado y valida con el mes siguiente",
     "nodos": [
         {"id": "f1", "texto": "Fold 1", "x": 0.7, "y": 1.9, "w": 1.5, "h": 0.8, "estilo": "negro"},
         {"id": "f2", "texto": "Fold 2", "x": 0.7, "y": 2.95, "w": 1.5, "h": 0.8, "estilo": "negro"},
         {"id": "f3", "texto": "Fold 3", "x": 0.7, "y": 4.0, "w": 1.5, "h": 0.8, "estilo": "negro"},
         {"id": "e1", "texto": "Entrena: enero a marzo", "x": 2.5, "y": 1.9, "w": 5.0, "h": 0.8},
         {"id": "v1", "texto": "Valida: abril", "x": 7.6, "y": 1.9, "w": 1.6, "h": 0.8, "estilo": "celeste", "size": 14},
         {"id": "e2", "texto": "Entrena: enero a abril", "x": 2.5, "y": 2.95, "w": 6.7, "h": 0.8},
         {"id": "v2", "texto": "Valida: mayo", "x": 9.3, "y": 2.95, "w": 1.6, "h": 0.8, "estilo": "celeste", "size": 14},
         {"id": "e3", "texto": "Entrena: enero a mayo", "x": 2.5, "y": 4.0, "w": 8.4, "h": 0.8},
         {"id": "v3", "texto": "Valida: junio", "x": 11.0, "y": 4.0, "w": 1.6, "h": 0.8, "estilo": "celeste", "size": 14},
         {"id": "x", "texto": "Prueba final: julio, se usa una sola vez", "x": 2.5, "y": 5.15, "w": 10.1, "h": 0.75, "estilo": "oscuro"},
     ],
     "flechas": [],
     "nota": "En scikit-learn: TimeSeriesSplit, o una partición por fecha armada a mano.",
     "notas": "Los reclamos de Conecta cambian con el tiempo: hay tormentas, cortes masivos y cambios de planes. Una partición aleatoria mezcla meses y deja que el modelo vea el futuro. La validación temporal entrena siempre con el pasado y valida con el período siguiente, como va a pasar en producción. TimeSeriesSplit de scikit-learn hace estos cortes si los datos están ordenados por fecha. Al final queda un mes de prueba que se mira una sola vez, para informar el resultado."},

    {"tipo": "tarjetas", "titulo": "Ingeniería de características",
     "subtitulo": "Mejores variables suelen ganarle a un modelo más complejo",
     "tarjetas": [
         {"titulo": "Construir", "items": ["Reclamos en los últimos 30 días",
                                          "Cortes activos en la zona", "Hora y día del reclamo"]},
         {"titulo": "Seleccionar", "items": ["Filtro: información mutua",
                                            "Envoltura: RFE", "Embebida: L1 o importancia"]},
         {"titulo": "Representar", "items": ["Texto como TF-IDF",
                                            "O como embeddings densos", "Textos parecidos, vectores cercanos"]},
     ],
     "nota": "La selección también se ajusta dentro del pipeline: hecha con todos los datos es fuga.",
     "imagen": "caminos",
     "alto": 2.5,
     "notas": "Construir variables es traducir conocimiento del negocio: un cliente con cuatro reclamos en el último mes, o un reclamo en una zona con un corte activo, probablemente sea urgente. Para seleccionar hay tres familias: filtros como la información mutua, métodos de envoltura como RFE y métodos embebidos como la regularización L1 o la importancia de un bosque. Para el texto, TF-IDF cuenta palabras ponderadas; un embedding es un vector denso de cientos de dimensiones, calculado por un modelo preentrenado, donde sin conexión desde ayer y no tengo internet quedan cerca aunque no compartan palabras. Seleccionar variables mirando todo el conjunto es una fuga muy común."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Pipeline con scikit-learn, con fuga y sin fuga",
     "notas": "Pasamos a la parte práctica."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Armamos el pipeline de Conecta y medimos el efecto de una fuga",
     "imagen": "computadora",
     "objetivo": "Validar un modelo de prioridad con un pipeline sin fuga y compararlo con dos versiones con fuga.",
     "pasos": ["Generar datos sintéticos de reclamos con faltantes",
               "Armar ColumnTransformer con imputación, one-hot y escalado",
               "Validar el pipeline completo con cross_val_score",
               "Repetir preprocesando todo antes de validar",
               "Agregar una variable del futuro y comparar el AUC"],
     "herramientas": ["Python", "pandas", "scikit-learn"],
     "notas": "Trabajamos con datos sintéticos para que todos tengan los mismos números; en el TP cada grupo lo aplica a sus datos. El objetivo no es el mejor modelo sino un procedimiento de validación honesto. Guarden el código en src, porque la semana que viene lo reutilizamos con MLflow."},

    {"tipo": "codigo", "titulo": "Datos de reclamos",
     "subtitulo": "Un conjunto sintético con la forma de los datos de Conecta",
     "archivo": "src/datos.py",
     "codigo": """import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 5000
df = pd.DataFrame({
    "tipo": rng.choice(["corte", "lentitud", "factura"], n),
    "plan": rng.choice(["basico", "hogar", "pro"], n),
    "zona": rng.choice(["norte", "sur", "centro", "oeste"], n),
    "antiguedad_meses": rng.integers(1, 120, n).astype(float),
    "reclamos_previos": rng.poisson(1.5, n),
    "red_degradada": rng.integers(0, 2, n),
})
z = (1.6 * (df["tipo"] == "corte") + 0.5 * df["reclamos_previos"]
     + 1.2 * df["red_degradada"] - 0.01 * df["antiguedad_meses"] - 1.6)
df["urgente"] = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)

# Faltantes, como en los datos reales
df.loc[rng.random(n) < 0.10, "antiguedad_meses"] = np.nan
df.loc[rng.random(n) < 0.05, "zona"] = np.nan""",
     "explicacion": ["Semilla fija: todos ven lo mismo", "Seis variables y la etiqueta",
                     "Urgencia con una regla logística", "10% de antigüedad faltante",
                     "5% de zona faltante"],
     "notas": "Generamos 5000 reclamos con tres variables categóricas y tres numéricas. La etiqueta urgente sale de una función logística: los cortes, los reclamos previos y la red degradada suben la probabilidad, y la antigüedad la baja un poco. Después borramos valores al azar para tener faltantes que imputar. Con la semilla 42 todos obtienen exactamente los mismos datos."},

    {"tipo": "codigo", "titulo": "Pipeline sin fuga",
     "subtitulo": "Las transformaciones se ajustan dentro de cada fold",
     "archivo": "src/pipeline.py",
     "codigo": """from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from datos import df

NUM = ["antiguedad_meses", "reclamos_previos", "red_degradada"]
CAT = ["tipo", "plan", "zona"]

def preprocesador(num=NUM, cat=CAT):
    numericas = make_pipeline(SimpleImputer(strategy="median"),
                              StandardScaler())
    categoricas = make_pipeline(SimpleImputer(strategy="most_frequent"),
                                OneHotEncoder(handle_unknown="ignore"))
    return ColumnTransformer([("num", numericas, num),
                              ("cat", categoricas, cat)])

X, y = df[NUM + CAT], df["urgente"]
modelo = make_pipeline(preprocesador(), LogisticRegression(max_iter=1000))
auc = cross_val_score(modelo, X, y, cv=5, scoring="roc_auc")
print(f"Sin fuga: AUC {auc.mean():.3f} ± {auc.std():.3f}")""",
     "explicacion": ["Un pipeline por tipo de columna", "handle_unknown evita errores con zonas nuevas",
                     "El modelo va dentro del pipeline", "cross_val_score reajusta todo en cada fold",
                     "Resultado: AUC 0,777 ± 0,019"],
     "notas": "La función preprocesador arma el ColumnTransformer; la dejamos como función para reutilizarla con otras columnas. El punto clave es que el objeto que pasamos a cross_val_score es el pipeline completo, con el preprocesamiento adentro. En cada uno de los cinco folds, la mediana, la moda y las categorías se calculan solo con los cuatro quintos de entrenamiento. El resultado es un AUC de 0,777 con un desvío de 0,019 entre folds."},

    {"tipo": "filas", "titulo": "Dos fugas a propósito",
     "subtitulo": "Antes de correrlas, ¿cuál creen que infla más el AUC?",
     "ancho_etiqueta": 2.6,
     "filas": [
         ["Fuga 1", "Preprocesar todo el conjunto y después validar solo el modelo"],
         ["Qué ve", "Medianas, medias y categorías de los folds de prueba"],
         ["Fuga 2", "Agregar las horas que tardó en resolverse el reclamo"],
         ["Qué ve", "Un dato que existe recién después de atender el reclamo"],
     ],
     "notas": "Antes de mostrar el código, pidan a los estudiantes que apuesten. La primera fuga es la del parcial: el preprocesamiento se ajusta con todos los datos antes de la validación cruzada. La segunda es una fuga del objetivo: las horas de resolución dependen de la prioridad que se le dio al reclamo, así que contienen la respuesta. La mayoría suele apostar a que las dos inflan mucho el AUC."},

    {"tipo": "codigo", "titulo": "La versión con fuga",
     "subtitulo": "Mismo modelo, dos formas de hacer trampa sin querer",
     "archivo": "src/fuga.py",
     "codigo": """import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from pipeline import CAT, NUM, X, df, preprocesador, y
# Fuga 1: preprocesar TODO el conjunto antes de validar
X_todo = preprocesador().fit_transform(X)  # ve los folds de prueba
auc1 = cross_val_score(LogisticRegression(max_iter=1000), X_todo, y,
                       cv=5, scoring="roc_auc")
print(f"Preprocesado afuera: AUC {auc1.mean():.3f}")

# Fuga 2: una variable que se conoce DESPUÉS de atender el reclamo
rng = np.random.default_rng(0)
df["horas_resolucion"] = np.where(df["urgente"] == 1,
                                  rng.gamma(2, 3, len(df)),
                                  rng.gamma(2, 12, len(df)))
num2 = NUM + ["horas_resolucion"]
modelo2 = make_pipeline(preprocesador(num2),
                        LogisticRegression(max_iter=1000))
auc2 = cross_val_score(modelo2, df[num2 + CAT], y, cv=5,
                       scoring="roc_auc")
print(f"Con horas_resolucion: AUC {auc2.mean():.3f}")""",
     "explicacion": ["fit_transform antes de partir: fuga", "Los urgentes se resuelven más rápido",
                     "Esa variable contiene la respuesta", "Comparen los tres AUC"],
     "notas": "En la fuga 1 llamamos a fit_transform con todo X y recién después validamos el modelo solo. En la fuga 2 simulamos las horas de resolución: los reclamos urgentes se atienden más rápido, con una media de 6 horas contra 24. Esa variable no existe cuando el reclamo entra, así que el modelo en producción no la tendría. Corran el script y anoten los tres valores."},

    {"tipo": "metricas", "titulo": "¿Cuánto engaña la fuga?", "imagen": "pregunta",
     "subtitulo": "AUC promedio en validación cruzada de 5 folds",
     "items": [
         {"valor": "0,777", "etiqueta": "Pipeline sin fuga: la estimación honesta"},
         {"valor": "0,777", "etiqueta": "Preprocesado afuera: igual acá, pero es un error"},
         {"valor": "0,931", "etiqueta": "Con horas de resolución: un modelo que no existe"},
     ],
     "nota": "Con target encoding o selección de variables, preprocesar afuera sí infla el resultado.",
     "notas": "La fuga del objetivo sube el AUC de 0,777 a 0,931: un modelo que parece excelente y en producción no puede funcionar. La fuga por preprocesar afuera da el mismo valor en este caso, porque una mediana y un desvío calculados con 5000 filas casi no cambian al sumar un quinto más. No se confíen: con transformaciones que miran la etiqueta, como el target encoding o la selección de variables, la diferencia es grande, y aunque no cambie el número el procedimiento es incorrecto y se corrige en el parcial."},

    {"tipo": "tabla", "titulo": "Hacia la Entrega 2",
     "subtitulo": "Se entrega en la semana 8, después de la clase de MLflow",
     "encabezados": ["Pieza", "Qué tener hoy"],
     "anchos": [3, 8.9],
     "filas": [
         ["Conocimiento", "Reglas o red bayesiana de la unidad 2, ya en el repositorio"],
         ["Datos", "Partición de prueba separada y, si hay fechas, partición temporal"],
         ["Pipeline", "ColumnTransformer con todas las transformaciones adentro"],
         ["Variables", "Revisión de cada variable: ¿existe al momento de predecir?"],
         ["Referencia", "Un modelo trivial validado, como DummyClassifier"],
     ],
     "notas": "La Entrega 2 vence el día anterior a la clase de la semana 8, después de que veamos MLflow, e incluye la base de conocimiento o la red bayesiana, el pipeline sin fuga, un modelo de referencia, al menos tres candidatos comparados en MLflow y un informe corto. Hoy ya pueden dejar listo el pipeline y la revisión de variables. Escriban en el informe, variable por variable, por qué está disponible al predecir: es lo primero que vamos a revisar."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Un pipeline escala con la media de todo el conjunto antes de partirlo. ¿Qué corregís?",
     "imagen": "pensando",
     "opciones": ["Usar MinMaxScaler en lugar de StandardScaler", "Escalar después de entrenar el modelo",
                  "Ajustar el escalador solo con el entrenamiento, dentro de un Pipeline",
                  "Nada: el escalado no puede producir fuga"],
     "correcta": 2,
     "notas": "La respuesta correcta es ajustar el escalador solo con el entrenamiento, y la forma más segura es ponerlo dentro de un Pipeline para que se reajuste en cada fold. Cambiar de escalador no resuelve nada, porque MinMaxScaler también aprende parámetros de los datos. Escalar después de entrenar no tiene sentido. Y aunque a veces el efecto numérico sea chico, el procedimiento usa información de prueba y es fuga."},

    {"tipo": "cierre", "detalle": "Selección de modelos, hiperparámetros, deep learning y MLflow",
     "notas": "La próxima clase comparamos modelos, buscamos hiperparámetros y registramos los experimentos en MLflow. Traigan el pipeline de hoy funcionando sobre sus datos: lo vamos a usar para registrar sus experimentos, que son parte de la Entrega 2."},
]
