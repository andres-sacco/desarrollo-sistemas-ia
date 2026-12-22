ARCHIVO = "DSIA_S07_Seleccion_de_modelos_y_experimentos"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Selección de modelos, deep learning y experimentos reproducibles",
     "notas": "Seguimos con la unidad 3. La clase pasada armamos un pipeline sin fuga; hoy decidimos qué modelo poner al final de ese pipeline y cómo ajustar sus hiperparámetros. Después vemos redes neuronales, transfer learning y modelos fundacionales usados por API, y cerramos con reproducibilidad. En el laboratorio registramos los experimentos en MLflow. Hoy es la Entrega 2 del TP."},

    {"tipo": "letras", "titulo": "¿Qué vamos a ver hoy?",
     "subtitulo": "Cuatro decisiones para pasar de un pipeline a un modelo elegido",
     "imagen": "tableros",
     "items": [
         {"letra": "M", "titulo": "Modelos", "texto": "Árboles, ensambles y regularización"},
         {"letra": "H", "titulo": "Hiperparámetros", "texto": "Búsqueda en grilla, aleatoria y bayesiana"},
         {"letra": "D", "titulo": "Deep learning", "texto": "Redes, transferencia y modelos fundacionales"},
         {"letra": "R", "titulo": "Reproducibilidad", "texto": "Semillas, entornos y MLflow"},
     ],
     "notas": "Hoy tomamos cuatro decisiones. Qué familia de modelos usar para los datos tabulares de Conecta. Cómo elegir sus hiperparámetros sin hacer trampa con la validación. Cuándo conviene una red neuronal o un modelo fundacional, por ejemplo para el texto del reclamo. Y cómo dejar todo registrado para que cualquiera reproduzca el resultado, que es lo que pide la Entrega 2."},

    {"tipo": "tabla", "titulo": "Árboles y ensambles",
     "subtitulo": "Los modelos más usados con datos tabulares",
     "encabezados": ["Modelo", "Cómo funciona", "A favor", "En contra"],
     "anchos": [2.4, 4.2, 2.7, 2.7],
     "filas": [
         ["Árbol de decisión", "Parte los datos con preguntas sobre una variable",
          "Se lee y se explica", "Varianza alta"],
         ["Random forest", "Promedia muchos árboles con datos y variables al azar",
          "Robusto, pocos ajustes", "Más pesado, menos legible"],
         ["Gradient boosting", "Suma árboles chicos que corrigen errores previos",
          "Suele rendir mejor", "Más hiperparámetros, sobreajusta"],
         ["Boosting por histogramas", "Agrupa cada variable en intervalos antes de partir",
          "Rápido, acepta faltantes", "Sensible a sus ajustes"],
     ],
     "notas": "Un árbol de decisión hace preguntas como si el tipo es corte y la red está degradada; es fácil de explicar a un operador de Conecta, pero cambia mucho con pequeñas variaciones de los datos. Random forest entrena cientos de árboles sobre muestras bootstrap y subconjuntos de variables, y promedia: baja la varianza. Gradient boosting entrena árboles poco profundos en secuencia, cada uno sobre los errores del conjunto anterior: baja el sesgo. En datos tabulares, las implementaciones como XGBoost, LightGBM o HistGradientBoosting de scikit-learn suelen ser el punto de partida más fuerte. HistGradientBoostingClassifier agrupa los valores en intervalos, entrena mucho más rápido con muchos datos y acepta valores faltantes sin imputar."},

    {"tipo": "diagrama", "titulo": "Bagging y boosting",
     "subtitulo": "En paralelo para bajar la varianza, en serie para bajar el sesgo",
     "nodos": [
         {"id": "bd", "texto": "Muestras bootstrap", "x": 0.7, "y": 2.4, "w": 2.4, "h": 0.9, "estilo": "celeste"},
         {"id": "a1", "texto": "Árbol 1", "x": 4.0, "y": 1.7, "w": 1.9, "h": 0.55},
         {"id": "a2", "texto": "Árbol 2", "x": 4.0, "y": 2.575, "w": 1.9, "h": 0.55},
         {"id": "a3", "texto": "Árbol 3", "x": 4.0, "y": 3.45, "w": 1.9, "h": 0.55},
         {"id": "bv", "texto": "Promedio de los votos", "x": 6.8, "y": 2.4, "w": 2.6, "h": 0.9, "estilo": "negro"},
         {"id": "bn", "texto": "Random forest: árboles independientes", "x": 10.0, "y": 2.3, "w": 2.6, "h": 1.1, "estilo": "nota"},
         {"id": "b1", "texto": "Árbol 1", "x": 0.7, "y": 4.65, "w": 1.9, "h": 0.9},
         {"id": "b2", "texto": "Árbol 2", "x": 3.4, "y": 4.65, "w": 1.9, "h": 0.9},
         {"id": "b3", "texto": "Árbol 3", "x": 6.1, "y": 4.65, "w": 1.9, "h": 0.9},
         {"id": "bs", "texto": "Suma de los árboles", "x": 8.8, "y": 4.65, "w": 1.9, "h": 0.9, "estilo": "negro"},
         {"id": "gn", "texto": "Boosting: cada árbol corrige al anterior", "x": 11.0, "y": 4.5, "w": 1.65, "h": 1.2, "estilo": "nota", "size": 13},
     ],
     "flechas": [["bd", "a1"], ["bd", "a2"], ["bd", "a3"], ["a1", "bv"], ["a2", "bv"], ["a3", "bv"],
                 ["b1", "b2", "errores"], ["b2", "b3", "errores"], ["b3", "bs"]],
     "nota": "Bagging: bootstrap aggregating. Boosting: sumar modelos débiles en secuencia.",
     "notas": "Arriba, bagging: cada árbol ve una muestra con reemplazo de los reclamos y un subconjunto de variables, se entrenan en paralelo y la predicción final es el promedio. Como los errores de árboles distintos se compensan, baja la varianza. Abajo, boosting: el segundo árbol se entrena sobre lo que el primero predijo mal, el tercero sobre lo que quedó, y así. La tasa de aprendizaje controla cuánto aporta cada árbol; con una tasa baja hacen falta más árboles pero se sobreajusta menos."},

    {"tipo": "tarjetas", "titulo": "Regularización",
     "subtitulo": "Penalizar la complejidad para que el modelo generalice",
     "tarjetas": [
         {"titulo": "L2 (Ridge)", "items": ["Penaliza la suma de cuadrados",
                                           "Achica todos los coeficientes", "Útil con variables correlacionadas"]},
         {"titulo": "L1 (Lasso)", "items": ["Penaliza la suma de valores absolutos",
                                           "Lleva coeficientes a cero", "Selecciona variables"]},
         {"titulo": "En árboles", "items": ["Profundidad máxima",
                                           "Mínimo de muestras por hoja", "Tasa de aprendizaje baja"]},
     ],
     "nota": "La fuerza de la penalización es un hiperparámetro: se elige con validación cruzada.",
     "imagen": "seguridad",
     "alto": 2.5,
     "notas": "La regularización suma a la pérdida un término que castiga los coeficientes grandes. L2 suma los cuadrados y los achica a todos de forma pareja; L1 suma los valores absolutos y deja varios exactamente en cero, por lo que también selecciona variables. Elastic net combina las dos. En scikit-learn, Ridge y Lasso usan el parámetro alpha; en LogisticRegression los nombres cambiaron entre versiones, así que revisen la documentación de la que tengan instalada. En los árboles se regulariza limitando la profundidad, el tamaño de las hojas o la tasa de aprendizaje."},

    {"tipo": "metricas", "titulo": "¿Cuánto cuesta una grilla?", "imagen": "calendario",
     "subtitulo": "Cuatro hiperparámetros de un gradient boosting, cinco valores cada uno",
     "items": [
         {"valor": "625", "etiqueta": "Combinaciones: 5 × 5 × 5 × 5"},
         {"valor": "3.125", "etiqueta": "Entrenamientos con validación cruzada de 5 folds"},
         {"valor": "60", "etiqueta": "Pruebas de una búsqueda aleatoria con el mismo objetivo"},
     ],
     "nota": "La grilla crece de forma exponencial con cada hiperparámetro que se agrega.",
     "notas": "Supongamos que queremos ajustar la tasa de aprendizaje, la cantidad de árboles, la profundidad y el mínimo de muestras por hoja, con cinco valores cada uno. Son 625 combinaciones y, con validación cruzada de cinco folds, 3125 entrenamientos. Si cada uno tarda diez segundos, son casi nueve horas. Una búsqueda aleatoria con 60 pruebas tiene alta probabilidad de caer cerca del óptimo cuando solo unos pocos hiperparámetros importan de verdad, que es lo habitual."},

    {"tipo": "tabla", "titulo": "Tres formas de buscar",
     "subtitulo": "Mismo objetivo: el mejor puntaje de validación con el presupuesto disponible",
     "encabezados": ["Estrategia", "Cómo elige", "Cuándo conviene", "Herramienta"],
     "anchos": [2.1, 3.8, 2.9, 3.3],
     "filas": [
         ["Grilla", "Prueba todas las combinaciones de una lista", "Pocos hiperparámetros y valores",
          "GridSearchCV"],
         ["Aleatoria", "Muestrea combinaciones de distribuciones", "Muchos hiperparámetros, presupuesto fijo",
          "RandomizedSearchCV"],
         ["Bayesiana", "Usa las pruebas previas para proponer la siguiente", "Entrenamientos caros",
          "Optuna (TPE)"],
         ["Por mitades", "Evalúa todo con poco presupuesto y sigue con las mejores",
          "Muchos candidatos", "HalvingRandomSearchCV"],
     ],
     "notas": "La grilla es exhaustiva pero escala mal. La búsqueda aleatoria explora más valores distintos de cada hiperparámetro con el mismo presupuesto. La búsqueda bayesiana construye un modelo de qué zonas del espacio dieron buenos resultados y propone la próxima prueba ahí; Optuna usa por defecto el algoritmo TPE. La búsqueda por mitades sucesivas entrena a todos los candidatos con pocos datos, descarta la mitad peor y repite con más datos; en scikit-learn todavía es experimental y requiere importar enable_halving_search_cv. En todos los casos la búsqueda se hace con validación cruzada sobre el entrenamiento, y el conjunto de prueba se usa una sola vez al final; si no, la búsqueda misma se sobreajusta a la prueba."},

    {"tipo": "pasos", "titulo": "Optuna en cuatro pasos",
     "subtitulo": "Búsqueda bayesiana con pocas líneas de código",
     "pasos": [
         {"titulo": "Objetivo", "texto": "Una función que recibe un trial y devuelve el AUC"},
         {"titulo": "Sugerir", "texto": "trial.suggest_int y trial.suggest_float"},
         {"titulo": "Evaluar", "texto": "cross_val_score del pipeline completo"},
         {"titulo": "Optimizar", "texto": "create_study y optimize con n_trials"},
     ],
     "nota": "El mejor resultado queda en study.best_params y study.best_value.",
     "imagen": "busqueda",
     "alto": 1.5,
     "notas": "En Optuna definimos una función objetivo que recibe un objeto trial. Adentro pedimos valores, por ejemplo trial.suggest_int de max_depth entre 2 y 10, o trial.suggest_float de learning_rate entre 0,001 y 0,3 con log igual a True. Armamos el pipeline con esos valores, lo validamos con cross_val_score y devolvemos el promedio. Después creamos un estudio con direction igual a maximize y llamamos a optimize con, por ejemplo, 50 pruebas. Optuna se integra con MLflow para registrar cada prueba."},

    {"tipo": "cajas", "titulo": "Redes neuronales",
     "subtitulo": "Capas de funciones simples que aprenden representaciones",
     "cajas": [
         {"titulo": "Cómo funcionan", "items": ["Capas de neuronas con activación no lineal",
                                               "Retropropagación y descenso por gradiente",
                                               "Aprenden sus propias características"]},
         {"titulo": "Cuándo usarlas", "items": ["Texto, imágenes y audio",
                                               "Muchos datos etiquetados",
                                               "En tabulares suelen ganar los árboles"]},
     ],
     "imagen": "cerebro",
     "notas": "Una red neuronal es una composición de capas: cada neurona hace una suma ponderada de sus entradas y le aplica una función no lineal como ReLU. Se entrena con retropropagación, que calcula el gradiente de la pérdida respecto de cada peso, y algún optimizador de descenso por gradiente como Adam. Su ventaja es que aprende representaciones a partir de datos crudos, como el texto del reclamo. Para las variables tabulares de Conecta, un gradient boosting suele rendir igual o mejor con mucho menos costo."},

    {"tipo": "diagrama", "titulo": "Transfer learning",
     "subtitulo": "Reutilizar lo que un modelo aprendió con millones de textos",
     "nodos": [
         {"id": "g", "texto": "Modelo preentrenado con texto general", "x": 0.7, "y": 3.25, "w": 2.9, "h": 1.5, "estilo": "celeste"},
         {"id": "mk", "texto": "Ajuste con 5.000 reclamos etiquetados", "x": 4.3, "y": 1.75, "w": 5.0, "h": 4.5, "estilo": "marco"},
         {"id": "b", "texto": "Capas base: congeladas o ajuste fino suave", "x": 4.6, "y": 2.4, "w": 4.4, "h": 1.5},
         {"id": "h", "texto": "Cabeza nueva: urgente sí o no", "x": 4.6, "y": 4.4, "w": 4.4, "h": 1.5, "estilo": "negro"},
         {"id": "c", "texto": "Clasificador de reclamos", "x": 10.0, "y": 3.25, "w": 2.6, "h": 1.5, "estilo": "oscuro"},
     ],
     "flechas": [["g", "mk"], ["b", "h"], ["mk", "c"]],
     "nota": "Con pocos datos, congelar la base; con más datos, ajuste fino de todas las capas.",
     "notas": "Entrenar un modelo de lenguaje desde cero requiere enormes cantidades de texto y cómputo. Transfer learning parte de un modelo preentrenado que ya representa bien el español y le agrega una cabeza nueva para nuestra tarea. Si tenemos pocos reclamos etiquetados, congelamos la base y entrenamos solo la cabeza, o directamente usamos los embeddings como variables. Con más datos hacemos ajuste fino de todas las capas con una tasa de aprendizaje baja. Existen además técnicas de ajuste eficiente, como LoRA, que entrenan una fracción pequeña de los parámetros."},

    {"tipo": "tabla", "titulo": "Modelos fundacionales por API",
     "subtitulo": "Un LLM puede clasificar o resumir el reclamo sin entrenar nada",
     "encabezados": ["Aspecto", "A favor", "Cuidado"],
     "anchos": [2.4, 4.6, 4.9],
     "filas": [
         ["Calidad", "Funciona sin ejemplos o con pocos", "Medirla con reclamos etiquetados"],
         ["Costo", "Sin infraestructura propia", "Se paga por token y crece con el volumen"],
         ["Latencia", "Respuestas en segundos", "Más lento que un modelo local"],
         ["Privacidad", "Contratos con el proveedor", "Datos personales salen a un tercero"],
         ["Reproducibilidad", "Prompt versionado como código", "Fijar la versión del modelo"],
     ],
     "notas": "Un modelo fundacional es un modelo grande preentrenado que se adapta a muchas tareas; por API lo usamos sin entrenarlo. En Conecta podría resumir el reclamo para el operador o extraer el tipo de problema del texto libre. Antes de adoptarlo hay que medirlo contra un conjunto etiquetado, como cualquier otro candidato. Hay que estimar el costo por reclamo, revisar si el texto lleva datos personales, que en Argentina protege la Ley 25.326, y fijar la versión del modelo y del prompt para poder reproducir los resultados."},

    {"tipo": "letras", "titulo": "Reproducibilidad",
     "subtitulo": "Otra persona tiene que obtener el mismo número con el mismo código",
     "imagen": "engranajes",
     "items": [
         {"letra": "S", "titulo": "Semillas", "texto": "random_state en particiones y modelos"},
         {"letra": "E", "titulo": "Entorno", "texto": "Versiones fijadas o una imagen Docker"},
         {"letra": "D", "titulo": "Datos", "texto": "Versión o hash del conjunto usado"},
         {"letra": "C", "titulo": "Código", "texto": "El commit de Git de cada experimento"},
         {"letra": "X", "titulo": "Experimentos", "texto": "Parámetros, métricas y artefactos en MLflow"},
     ],
     "notas": "Reproducir un resultado exige fijar cinco cosas. Las semillas, porque la partición y muchos modelos usan azar. El entorno, porque una versión distinta de scikit-learn puede cambiar resultados o nombres de parámetros. Los datos, que versionaremos con DVC la clase 9. El código, con el commit de cada corrida; MLflow lo registra solo si corremos desde un repositorio Git. Y el registro de cada experimento, que es lo que hacemos hoy con MLflow."},

    {"tipo": "diagrama", "titulo": "Cómo se organiza MLflow",
     "subtitulo": "Del experimento al modelo registrado",
     "nodos": [
         {"id": "ex", "texto": "Experimento: conecta-prioridad", "x": 0.7, "y": 1.7, "w": 6.6, "h": 4.65, "estilo": "marco"},
         {"id": "r1", "texto": "Run: logística", "x": 1.0, "y": 2.35, "w": 2.9, "h": 0.8},
         {"id": "r2", "texto": "Run: bosque", "x": 1.0, "y": 3.4, "w": 2.9, "h": 0.8},
         {"id": "r3", "texto": "Run: boosting", "x": 1.0, "y": 4.45, "w": 2.9, "h": 0.8},
         {"id": "ct", "texto": ["Cada run guarda:", "parámetros", "métricas", "artefactos"], "x": 4.3, "y": 2.35, "w": 2.7, "h": 2.9, "estilo": "nota"},
         {"id": "ui", "texto": "UI: comparar runs", "x": 1.0, "y": 5.45, "w": 6.0, "h": 0.7, "estilo": "celeste"},
         {"id": "reg", "texto": "Model Registry: conecta-prioridad", "x": 8.4, "y": 2.35, "w": 4.2, "h": 1.0, "estilo": "oscuro"},
         {"id": "v", "texto": "Versión 3 con alias champion", "x": 8.4, "y": 3.85, "w": 4.2, "h": 1.0, "estilo": "negro"},
         {"id": "sv", "texto": "Servicio: models:/conecta-prioridad@champion", "x": 8.4, "y": 5.35, "w": 4.2, "h": 1.0, "estilo": "celeste", "size": 14},
     ],
     "flechas": [["ex", "reg", "registrar"], ["reg", "v"], ["v", "sv", "carga"]],
     "notas": "Un experimento agrupa corridas, o runs, de un mismo problema. Cada run guarda los parámetros, las métricas y los artefactos, como el modelo serializado o un gráfico. La interfaz web permite ordenar y comparar runs. Cuando elegimos un modelo, lo registramos en el Model Registry: queda con nombre y número de versión, y le asignamos un alias como champion. El servicio carga models:/conecta-prioridad@champion y no un archivo suelto; eso lo usamos en la unidad 4."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Experimentos con MLflow",
     "notas": "Pasamos a la parte práctica."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Comparamos un modelo de referencia y tres candidatos en MLflow",
     "imagen": "escritorio",
     "objetivo": "Registrar cuatro modelos sobre el pipeline de la clase 6 y elegir uno comparando runs en la interfaz.",
     "pasos": ["Instalar MLflow 3 y reutilizar datos.py y el preprocesador",
               "Definir la referencia y tres candidatos con semilla",
               "Correr cada uno en un run: parámetros, métricas, modelo",
               "Abrir la interfaz con mlflow ui y ordenar por AUC",
               "Registrar el mejor modelo en el Model Registry"],
     "herramientas": ["Python", "scikit-learn", "MLflow"],
     "notas": "Reutilizamos el código de la clase pasada: el archivo datos.py y la función preprocesador, ahora en un módulo conecta.py sin el cross_val_score final. El modelo de referencia es un DummyClassifier: cualquier candidato que no le gane claramente no sirve. Corran el script, abran la interfaz en localhost puerto 5000 y comparen los runs. Esto mismo es lo que pide la Entrega 2 sobre sus datos."},

    {"tipo": "codigo", "titulo": "Los candidatos",
     "subtitulo": "Una referencia trivial y tres modelos, con semilla fija",
     "archivo": "src/candidatos.py",
     "codigo": """from sklearn.dummy import DummyClassifier
from sklearn.ensemble import (GradientBoostingClassifier,
                              RandomForestClassifier)
from sklearn.linear_model import LogisticRegression

SEMILLA = 42
CANDIDATOS = {
    "referencia": DummyClassifier(strategy="prior"),
    "logistica": LogisticRegression(max_iter=1000),
    "bosque": RandomForestClassifier(n_estimators=300, max_depth=8,
                                     random_state=SEMILLA),
    "boosting": GradientBoostingClassifier(learning_rate=0.05,
                                           random_state=SEMILLA),
}""",
     "explicacion": ["La referencia predice la tasa base", "Un modelo lineal y dos ensambles",
                     "La semilla fija el azar de los ensambles", "Agregar un candidato es una línea"],
     "notas": "DummyClassifier con strategy prior devuelve siempre la proporción de urgentes; su AUC es 0,5 y marca el piso. Elegimos una regresión logística, un random forest con profundidad limitada y un gradient boosting con tasa de aprendizaje baja. La semilla queda en una constante para reutilizarla en la partición. Tener los candidatos en un diccionario hace que el experimento sea un simple recorrido."},

    {"tipo": "codigo", "titulo": "Un run por candidato",
     "subtitulo": "Cada corrida queda registrada con sus parámetros, métricas y modelo",
     "archivo": "src/experimentos.py",
     "codigo": """import mlflow
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from candidatos import CANDIDATOS, SEMILLA
from conecta import X, preprocesador, y

mlflow.set_experiment("conecta-prioridad")
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

for nombre, clf in CANDIDATOS.items():
    with mlflow.start_run(run_name=nombre):
        modelo = make_pipeline(preprocesador(), clf)
        auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
        mlflow.log_param("modelo", nombre)
        mlflow.log_params(clf.get_params())
        mlflow.log_metric("auc_media", auc.mean())
        mlflow.log_metric("auc_desvio", auc.std())
        modelo.fit(X, y)
        mlflow.sklearn.log_model(modelo, name="modelo",
                                 serialization_format="cloudpickle",
                                 input_example=X.head(3))
        print(f"{nombre:13s} AUC {auc.mean():.3f} ± {auc.std():.3f}")""",
     "explicacion": ["Mismos folds para todos", "Un run por candidato",
                     "log_params guarda todos los hiperparámetros",
                     "El modelo se guarda con un ejemplo de entrada",
                     "Después: mlflow ui en la terminal"],
     "notas": "Usamos los mismos cinco folds estratificados para todos los candidatos, así la comparación es justa. Dentro de cada run registramos el nombre, todos los hiperparámetros con get_params, la media y el desvío del AUC, y el pipeline entrenado con todos los datos de entrenamiento. Pedimos formato cloudpickle porque MLflow 3 usa skops por defecto y rechaza algunos tipos del OneHotEncoder; MLflow avisa que pickle puede ejecutar código al cargarse, así que solo carguen modelos propios. Resultado: referencia 0,500, logística 0,776, bosque 0,762 y boosting 0,774, todos con desvío de 0,011 salvo la referencia. Como los datos se generaron con una función logística, el modelo más simple gana: más complejo no siempre es mejor."},

    {"tipo": "filas", "titulo": "Entrega 2: semana que viene",
     "subtitulo": "Conocimiento y modelo base, con experimentos registrados",
     "ancho_etiqueta": 2.6,
     "filas": [
         ["Conocimiento", "Base de reglas u ontología, o una red bayesiana"],
         ["Pipeline", "Preparación de datos sin fuga, dentro de un Pipeline"],
         ["Referencia", "Un modelo trivial que marque el piso"],
         ["Candidatos", "Al menos tres, comparados en MLflow"],
         ["Informe", "Corto: resultados, elección justificada y próximos pasos"],
     ],
     "notas": "La Entrega 2 vale el 20 por ciento del TP y cubre las unidades 2 y 3. Además del código, el repositorio tiene que permitir reproducir los runs: requirements fijado, semillas y un README que diga qué comando correr. En el informe expliquen por qué eligieron el modelo con la media y el desvío de la validación, no solo con el mejor número. Vence el día anterior a la próxima clase, así que tienen una semana para registrar sus propios experimentos con lo que vimos hoy. Las correcciones vuelven en los siete días siguientes."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Dos modelos: A tiene AUC 0,81 ± 0,04 y B 0,80 ± 0,01. ¿Qué concluís?",
     "imagen": "pensando",
     "opciones": ["A es claramente mejor porque tiene mayor AUC",
                  "La diferencia es chica frente a la variación: elegir por otros criterios",
                  "B es mejor porque su desvío es más bajo, siempre",
                  "Hay que elegir según el AUC en el conjunto de prueba"],
     "correcta": 1,
     "notas": "La diferencia de medias es 0,01 y el desvío de A entre folds es 0,04: con esa variación no podemos afirmar que A sea mejor. Conviene decidir por otros criterios, como la estabilidad, la latencia, el costo o la interpretabilidad; B es más estable y podría ser la mejor elección, pero no siempre. Elegir mirando el conjunto de prueba convierte a la prueba en validación y deja la estimación final optimista. Este razonamiento es el que pide el ejercicio 3 del parcial."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "¿Cómo ajustás 6 hiperparámetros si cada entrenamiento tarda 20 minutos?",
     "imagen": "dudas",
     "opciones": ["Búsqueda en grilla con cinco valores cada uno",
                  "Búsqueda bayesiana, por ejemplo con Optuna",
                  "Probar a mano hasta que el resultado sea bueno",
                  "Elegir los valores por defecto sin validar"],
     "correcta": 1,
     "notas": "Con seis hiperparámetros y cinco valores, la grilla tiene 15.625 combinaciones: a 20 minutos cada una, más de 200 días sin contar la validación cruzada. Cuando cada evaluación es cara conviene una búsqueda bayesiana, que usa los resultados anteriores para elegir la próxima prueba; una aleatoria con presupuesto fijo también sería razonable. Probar a mano no es reproducible y los valores por defecto pueden servir como punto de partida, pero hay que validarlos."},

    {"tipo": "cierre", "detalle": "Arquitecturas de despliegue y modelos como servicio: API y contenedores",
     "notas": "La próxima clase empezamos la unidad 4: llevamos el modelo elegido a producción como una API con FastAPI dentro de un contenedor Docker. Traigan Docker instalado y el modelo de hoy guardado."},
]
