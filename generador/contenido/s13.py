ARCHIVO = "DSIA_S13_Metricas_validacion_y_diseno_de_experimentos"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Métricas, validación y diseño de experimentos",
     "notas": "Hoy arrancamos la unidad 6, evaluación de desempeño. Ya sabemos entrenar, desplegar y decidir; ahora tenemos que poder afirmar con fundamento que un modelo es bueno, o mejor que otro. Hoy elegimos métricas según la tarea, diseñamos particiones y experimentos que no nos engañen, y calibramos las probabilidades que el motor de decisión necesita."},

    {"tipo": "tarjetas", "titulo": "Agenda de hoy",
     "subtitulo": "Elegir la métrica, diseñar el experimento y confiar en las probabilidades",
     "tarjetas": [
         {"titulo": "Clasificación", "items": ["Matriz y F1", "ROC y PR"]},
         {"titulo": "Otras tareas", "items": ["Regresión y ranking", "BLEU y ROUGE"]},
         {"titulo": "Experimentos", "items": ["Validación temporal", "Bootstrap y pruebas"]},
         {"titulo": "Calibración", "items": ["Curva y Brier", "Costo-beneficio"]},
     ],
     "nota": "Laboratorio: curvas ROC y PR, calibración y validación cruzada con scikit-learn.",
     "imagen": "lupa_datos",
     "notas": "La clase tiene tres bloques. Primero, qué métrica usar para clasificación, regresión, ranking y texto generado. Segundo, cómo diseñar la evaluación: particiones, validación cruzada y temporal, intervalos de confianza y pruebas de significancia. Tercero, calibración y análisis costo-beneficio, que conecta con el umbral de la clase 11."},

    {"tipo": "diagrama", "titulo": "Matriz de confusión",
     "subtitulo": "Modelo de prioridad de Conecta: 10.000 reclamos, 8 % urgentes, umbral 0,5",
     "nodos": [
         {"id": "pu", "texto": "Predicho urgente", "x": 3.2, "y": 1.9, "w": 2.6, "h": 0.7, "estilo": "celeste"},
         {"id": "pn", "texto": "Predicho no urgente", "x": 6.0, "y": 1.9, "w": 2.6, "h": 0.7, "estilo": "celeste"},
         {"id": "ru", "texto": "Real urgente (800)", "x": 0.7, "y": 2.8, "w": 2.3, "h": 1.5},
         {"id": "rn", "texto": "Real no urgente (9.200)", "x": 0.7, "y": 4.5, "w": 2.3, "h": 1.5},
         {"id": "vp", "texto": "VP = 600", "x": 3.2, "y": 2.8, "w": 2.6, "h": 1.5, "estilo": "oscuro", "size": 24},
         {"id": "fn", "texto": "FN = 200", "x": 6.0, "y": 2.8, "w": 2.6, "h": 1.5, "estilo": "negro", "size": 24, "bold": True},
         {"id": "fp", "texto": "FP = 400", "x": 3.2, "y": 4.5, "w": 2.6, "h": 1.5, "estilo": "negro", "size": 24, "bold": True},
         {"id": "vn", "texto": "VN = 8.800", "x": 6.0, "y": 4.5, "w": 2.6, "h": 1.5, "estilo": "oscuro", "size": 24},
         {"id": "f", "texto": ["Exactitud = 9.400 / 10.000 = 0,94", "Precisión = 600 / 1.000 = 0,60",
                               "Exhaustividad = 600 / 800 = 0,75", "F1 = 2 · P · E / (P + E) = 0,67"],
          "x": 9.0, "y": 1.9, "w": 3.7, "h": 4.1, "estilo": "nota"},
     ],
     "nota": "Un modelo que nunca marca urgente logra 0,92 de exactitud y no detecta ni un reclamo urgente.",
     "notas": "La matriz de confusión cruza la clase real con la predicha. Precisión responde de los que marqué urgentes, cuántos lo eran: 600 de 1.000. Exhaustividad, o recall, responde de los urgentes, cuántos encontré: 600 de 800. F1 es la media armónica de las dos y queda en 0,67. La exactitud da 0,94 y parece excelente, pero con 8 por ciento de urgentes, el modelo trivial que dice siempre no urgente ya tiene 0,92. Con clases desbalanceadas la exactitud casi no informa."},

    {"tipo": "grafico", "titulo": "Curva ROC",
     "subtitulo": "Tasa de verdaderos positivos contra tasa de falsos positivos, en todos los umbrales",
     "tipo_grafico": "dispersion",
     "series": {"Bosque aleatorio (AUC 0,89)": [(0, 0), (0.005, 0.51), (0.01, 0.56), (0.02, 0.62), (0.05, 0.70),
                                                (0.1, 0.75), (0.2, 0.81), (0.3, 0.87), (0.4, 0.90), (0.5, 0.93),
                                                (0.6, 0.94), (0.8, 0.98), (1, 1)],
                "Clasificador al azar (AUC 0,5)": [(0, 0), (1, 1)]},
     "eje_x": "Tasa de falsos positivos", "eje_y": "Tasa de verdaderos positivos",
     "x_min": 0, "x_max": 1, "y_min": 0, "y_max": 1,
     "comentario": ["Cada punto es un umbral", "Arriba a la izquierda es mejor", "AUC: probabilidad de ordenar bien un par",
                    "La diagonal es el azar"],
     "notas": "Esta es la curva ROC del bosque aleatorio del laboratorio, sobre datos sintéticos con 8 por ciento de positivos. Cada punto corresponde a un umbral: bajarlo sube los verdaderos positivos y también los falsos. El área bajo la curva, 0,89, es la probabilidad de que el modelo le dé más puntaje a un urgente elegido al azar que a un no urgente elegido al azar. La diagonal es un clasificador que tira una moneda. ROC-AUC no depende del umbral ni de la prevalencia, y eso es una ventaja y un límite a la vez."},

    {"tipo": "tabla", "titulo": "ROC-AUC, PR-AUC o F1",
     "subtitulo": "La métrica depende del desbalance y de si ya hay un umbral elegido",
     "encabezados": ["Métrica", "Qué resume", "Cuándo preferirla"],
     "filas": [
         ["ROC-AUC", "Verdaderos contra falsos positivos, todos los umbrales", "Clases parejas o comparar cómo ordenan"],
         ["PR-AUC (AP)", "Precisión contra exhaustividad, todos los umbrales", "Positivos raros: urgentes, fraude, fallas"],
         ["F1", "Media armónica de P y E en un umbral", "Umbral fijo y errores de peso parecido"],
         ["Costo esperado", "Cada error pesado por su precio", "Hay matriz de costos: decide el negocio"],
     ],
     "notas": "Con desbalance fuerte, la tasa de falsos positivos se calcula sobre miles de negativos y queda chica aunque haya muchos falsos positivos en números absolutos. Por eso ROC-AUC puede verse excelente mientras la precisión es pobre. PR-AUC, o precisión promedio, se concentra en la clase positiva, y su referencia del azar es la prevalencia, no 0,5. En el laboratorio vamos a ver ROC-AUC de 0,89 y PR-AUC de 0,72 para el mismo modelo. Si ya hay un umbral y una matriz de costos, la métrica que manda es el costo."},

    {"tipo": "letras", "titulo": "Métricas de regresión",
     "subtitulo": "Ejemplo: predecir las horas hasta resolver un reclamo",
     "imagen": "calendario",
     "items": [
         {"letra": "MAE", "titulo": "Error absoluto medio", "texto": "Promedio de |y − ŷ|, en horas; robusto a extremos"},
         {"letra": "RMSE", "titulo": "Raíz del error cuadrático medio", "texto": "Castiga más los errores grandes"},
         {"letra": "R²", "titulo": "Coeficiente de determinación", "texto": "1 − SS_res / SS_tot: varianza explicada"},
     ],
     "notas": "Supongamos cuatro reclamos con errores de 1, 2, 3 y 10 horas. El MAE es 4 horas: se lee directo en la unidad del problema. El RMSE es la raíz de 1 más 4 más 9 más 100, dividido 4, o sea 5,34 horas: el error de 10 horas pesa mucho más. Si un retraso grande es especialmente grave, conviene mirar RMSE; si no, MAE. R² compara contra predecir siempre la media: 1 es perfecto, 0 es igual a la media y puede ser negativo si el modelo es peor que eso."},

    {"tipo": "filas", "titulo": "Ranking: NDCG y MAP",
     "subtitulo": "¿El buscador del asistente pone primero los procedimientos útiles?",
     "ancho_etiqueta": 2.2,
     "filas": [
         ["Consulta", "«Corte de fibra en un edificio»: el buscador devuelve 4 procedimientos"],
         ["Relevancia", "Por posición: muy relevante (3), relevante (2), nada (0), algo (1)"],
         ["DCG", "3 / log₂2 + 2 / log₂3 + 0 / log₂4 + 1 / log₂5 = 4,69"],
         ["NDCG", "DCG / DCG ideal (orden 3, 2, 1, 0: 4,76) = 0,985"],
         ["AP y MAP", "Relevante si es mayor que 0: AP = (1/1 + 2/2 + 3/4) / 3 = 0,92; MAP promedia consultas"],
     ],
     "notas": "En la recuperación del RAG importa el orden: el LLM lee primero lo que aparece arriba. DCG suma la relevancia de cada resultado descontada por el logaritmo de su posición, y NDCG la divide por la del orden ideal, así que va de 0 a 1. Acá el único defecto es que el procedimiento irrelevante quedó tercero, y NDCG da 0,985. AP trabaja con relevancia binaria: promedia la precisión en cada posición donde aparece un relevante, y MAP es el promedio de AP sobre muchas consultas. Hay variantes de DCG con ganancia 2 a la relevancia menos 1; indiquen siempre cuál usan."},

    {"tipo": "cajas", "titulo": "Texto generado: BLEU y ROUGE",
     "subtitulo": "Comparan n-gramas con una respuesta de referencia",
     "lado": "der",
     "cajas": [
         {"titulo": "Qué miden", "items": ["BLEU: precisión de n-gramas", "ROUGE: exhaustividad de n-gramas",
                                          "Contra uno o más textos de referencia"]},
         {"titulo": "Límites", "items": ["No capturan el significado", "Castigan paráfrasis correctas",
                                        "No detectan datos inventados"]},
     ],
     "nota": "«El técnico irá mañana» y «Mañana lo visita un técnico»: mismo sentido, pocos n-gramas en común.",
     "imagen": "escritor",
     "notas": "BLEU nació para traducción automática: mide qué proporción de los n-gramas generados aparece en la referencia, con una penalización por brevedad. ROUGE nació para resúmenes y mide qué proporción de los n-gramas de la referencia aparece en lo generado. Son baratas y reproducibles, pero miden coincidencia de palabras, no de sentido. Una respuesta del asistente de Conecta puede tener buen ROUGE e inventar un plazo de visita. Por eso la clase que viene vemos evaluación de LLMs con fidelidad, LLM como juez y evaluación humana."},

    {"tipo": "cajas", "titulo": "Particiones y validación",
     "subtitulo": "Cada dato cumple un solo papel en cada experimento",
     "cajas": [
         {"titulo": "Tres conjuntos", "items": ["Entrenamiento: ajustar parámetros", "Validación: elegir modelo y umbral",
                                               "Prueba: una sola vez, al final"]},
         {"titulo": "Validación cruzada", "items": ["k pliegues; cada uno valida una vez", "Estratificada: igual proporción de urgentes",
                                                   "Por grupo: cada cliente en un pliegue"]},
     ],
     "imagen": "rompecabezas",
     "notas": "La regla es que la estimación final se haga con datos que no influyeron en ninguna decisión: ni en el entrenamiento, ni en la elección del modelo, ni en el umbral. La validación cruzada aprovecha mejor los datos: con k pliegues cada dato valida una vez y se reporta la media y la dispersión. Con desbalance usamos StratifiedKFold. Si un mismo cliente tiene muchos reclamos, hay que usar GroupKFold para que no aparezca en entrenamiento y validación a la vez: si no, el modelo memoriza al cliente y la estimación queda optimista."},

    {"tipo": "diagrama", "titulo": "Validación temporal",
     "subtitulo": "TimeSeriesSplit: entrenar con el pasado y probar con lo que viene",
     "nodos": [
         {"id": "l1", "texto": "Pliegue 1", "x": 0.7, "y": 1.9, "w": 1.8, "h": 0.8, "estilo": "nota"},
         {"id": "e1", "texto": "Entrena", "x": 2.8, "y": 1.9, "w": 2.4, "h": 0.8},
         {"id": "p1", "texto": "Prueba", "x": 5.3, "y": 1.9, "w": 2.4, "h": 0.8, "estilo": "celeste"},
         {"id": "l2", "texto": "Pliegue 2", "x": 0.7, "y": 3.0, "w": 1.8, "h": 0.8, "estilo": "nota"},
         {"id": "e2", "texto": "Entrena", "x": 2.8, "y": 3.0, "w": 4.9, "h": 0.8},
         {"id": "p2", "texto": "Prueba", "x": 7.8, "y": 3.0, "w": 2.4, "h": 0.8, "estilo": "celeste"},
         {"id": "l3", "texto": "Pliegue 3", "x": 0.7, "y": 4.1, "w": 1.8, "h": 0.8, "estilo": "nota"},
         {"id": "e3", "texto": "Entrena", "x": 2.8, "y": 4.1, "w": 7.4, "h": 0.8},
         {"id": "p3", "texto": "Prueba", "x": 10.3, "y": 4.1, "w": 2.4, "h": 0.8, "estilo": "celeste"},
         {"id": "t", "texto": "Reclamos ordenados por fecha de apertura  →", "x": 2.8, "y": 5.3, "w": 9.9, "h": 0.6,
          "estilo": "negro"},
     ],
     "nota": "Mezclar al azar datos con fecha deja entrenar con el futuro: la estimación queda optimista.",
     "notas": "Cuando los datos tienen orden temporal y el entorno cambia, como los reclamos de Conecta, la validación cruzada al azar es engañosa: entrena con reclamos de marzo para predecir los de enero. TimeSeriesSplit arma pliegues que siempre prueban con datos posteriores a los de entrenamiento, y la ventana de entrenamiento crece. Así simulamos lo que pasa en producción: entrenar con lo que ya pasó y predecir lo que viene. Si el desempeño cae de un pliegue al siguiente, es una señal de deriva."},

    {"tipo": "pasos", "titulo": "Intervalo por bootstrap",
     "subtitulo": "Cuánto podría variar la métrica con otra muestra de prueba",
     "pasos": [
         {"titulo": "Remuestrear", "texto": "n casos de prueba con reposición"},
         {"titulo": "Medir", "texto": "Calcular la métrica en esa muestra"},
         {"titulo": "Repetir", "texto": "1.000 veces o más"},
         {"titulo": "Intervalo", "texto": "Percentiles 2,5 y 97,5"},
     ],
     "nota": "Laboratorio: PR-AUC de 0,719 con un intervalo de confianza del 95 % de 0,681 a 0,753.",
     "imagen": "lapiz",
     "alto": 1.3,
     "notas": "Una métrica calculada sobre un conjunto de prueba es una estimación con error. El bootstrap estima ese error sin fórmulas: remuestrea los casos de prueba con reposición, recalcula la métrica muchas veces y toma los percentiles. En el laboratorio el intervalo del 95 por ciento para la PR-AUC va de 0,681 a 0,753. Si dos modelos difieren en 0,01 y los intervalos son de este ancho, no podemos afirmar que uno sea mejor. Informen siempre la métrica con su intervalo."},

    {"tipo": "tabla", "titulo": "Pruebas de significancia",
     "subtitulo": "¿La diferencia entre dos modelos es real o es ruido de la muestra?",
     "encabezados": ["Situación", "Prueba", "Cuidado"],
     "filas": [
         ["Mismo conjunto de prueba", "McNemar sobre los desacuerdos", "Solo cuentan los casos en que difieren"],
         ["Misma validación cruzada", "t pareada corregida (Nadeau y Bengio)", "Los pliegues no son independientes"],
         ["Cualquier métrica", "Bootstrap pareado de la diferencia", "Mismos índices para los dos modelos"],
         ["Muchas comparaciones", "Corrección de Holm o Bonferroni", "Con 20 pruebas al 5 %, una da positivo por azar"],
     ],
     "notas": "Para comparar dos clasificadores sobre el mismo conjunto de prueba, McNemar mira solo los casos en que uno acierta y el otro no. Con validación cruzada, la t de Student común exagera la significancia porque los pliegues comparten datos de entrenamiento; la corrección de Nadeau y Bengio lo compensa. El bootstrap pareado sirve para cualquier métrica: se remuestrean los mismos índices para los dos modelos y se mira si el intervalo de la diferencia incluye el cero. Y si prueban muchas variantes, corrijan por comparaciones múltiples."},

    {"tipo": "grafico", "titulo": "Curva de calibración",
     "subtitulo": "Si el modelo dice 0,8, ¿acierta el 80 % de las veces?",
     "tipo_grafico": "dispersion",
     "series": {"Naive Bayes sin calibrar": [(0.02, 0.03), (0.14, 0.07), (0.24, 0.09), (0.34, 0.17), (0.44, 0.19),
                                             (0.55, 0.33), (0.65, 0.38), (0.75, 0.39), (0.85, 0.55), (0.97, 0.91)],
                "Calibración perfecta": [(0, 0), (1, 1)]},
     "eje_x": "Probabilidad predicha (promedio del grupo)", "eje_y": "Proporción real de urgentes",
     "x_min": 0, "x_max": 1, "y_min": 0, "y_max": 1,
     "comentario": ["Debajo de la diagonal: sobreconfiado", "Dice 0,85 y acierta el 55 %",
                    "Brier: 0,055 sin calibrar, 0,049 con isotónica", "Sin calibrar, el umbral 0,20 no vale"],
     "notas": "La curva agrupa las predicciones en diez tramos y compara la probabilidad promedio predicha con la proporción real de positivos. Un modelo calibrado sigue la diagonal. Este naive Bayes del laboratorio queda por debajo: es sobreconfiado, cuando dice 0,85 los urgentes son el 55 por ciento. El puntaje de Brier es el error cuadrático medio entre probabilidad y resultado, y combina calibración y discriminación: baja de 0,055 a 0,049 al calibrar con regresión isotónica. Recuerden que la fórmula del umbral por costos supone probabilidades calibradas."},

    {"tipo": "metricas", "titulo": "Análisis costo-beneficio", "imagen": "estrategia",
     "subtitulo": "Pesos de costo por cada 10.000 reclamos, con C_FP = 3.000 y C_FN = 12.000",
     "items": [
         {"valor": "27,6 M", "etiqueta": "Priorizar todo: 9.200 falsos positivos"},
         {"valor": "9,6 M", "etiqueta": "No priorizar nada: 800 falsos negativos"},
         {"valor": "3,6 M", "etiqueta": "Umbral 0,5: 400 FP y 200 FN"},
         {"valor": "3,42 M", "etiqueta": "Umbral 0,20: 900 FP y 60 FN"},
     ],
     "nota": "Con 0,20 la precisión baja de 0,60 a 0,45, pero Conecta ahorra 180.000 pesos cada 10.000 reclamos.",
     "notas": "El análisis costo-beneficio traduce la matriz de confusión a dinero. Las dos referencias triviales, priorizar todo o nada, cuestan 27,6 y 9,6 millones. El modelo con umbral 0,5 baja a 3,6 millones y con el umbral por costos, 0,20, a 3,42 millones: encuentra 740 de los 800 urgentes a cambio de 500 falsos positivos más. La precisión cae, pero el negocio gana. Así se justifica un modelo frente a quien decide: en pesos, no en F1. Los conteos con umbral 0,20 son ilustrativos del caso."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Curvas, calibración y validación cruzada",
     "notas": "Pasamos a la parte práctica: medimos, calibramos y validamos con scikit-learn."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Evaluar un clasificador desbalanceado de punta a punta",
     "imagen": "computadora",
     "objetivo": "Medir con curvas ROC y PR, calibrar probabilidades y estimar la incertidumbre de las métricas.",
     "pasos": ["Entrenar un bosque con 8 % de positivos", "Graficar ROC y PR con su referencia de azar",
               "Calibrar un naive Bayes y comparar Brier", "Validar con StratifiedKFold y TimeSeriesSplit",
               "Calcular un intervalo bootstrap del AP"],
     "herramientas": ["scikit-learn", "NumPy", "Matplotlib"],
     "notas": "Los tres bloques de código se corren en orden en el mismo notebook o script, porque comparten variables. Usamos datos sintéticos con 8 por ciento de positivos, como los urgentes de Conecta. Al terminar, repitan todo con el modelo de su trabajo práctico: la Entrega 4 pide validación y calibración."},

    {"tipo": "codigo", "titulo": "Curvas ROC y PR",
     "subtitulo": "Las dos curvas del mismo modelo, con su referencia de azar",
     "archivo": "1_curvas.py",
     "codigo": """from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (PrecisionRecallDisplay, RocCurveDisplay,
                             average_precision_score, roc_auc_score)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=20_000, weights=[0.92],
                           class_sep=0.8, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=0)
rf = RandomForestClassifier(n_estimators=300, min_samples_leaf=5,
                            random_state=0, n_jobs=-1)
p = rf.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]

RocCurveDisplay.from_predictions(y_te, p, plot_chance_level=True)
PrecisionRecallDisplay.from_predictions(y_te, p,
                                        plot_chance_level=True)
print(f"ROC-AUC {roc_auc_score(y_te, p):.3f}")
print(f"PR-AUC (AP) {average_precision_score(y_te, p):.3f}")
print(f"prevalencia {y_te.mean():.3f}")   # PR-AUC del azar""",
     "explicacion": ["8 % de positivos, como Conecta", "Partición estratificada", "plot_chance_level: el azar",
                     "AP del azar = prevalencia"],
     "notas": "Generamos 20.000 casos con 8 por ciento de positivos y una separación moderada entre clases, y entrenamos un bosque aleatorio. Los métodos from_predictions grafican directamente a partir de las probabilidades, y plot_chance_level agrega la referencia: la diagonal en ROC y una recta horizontal en la prevalencia en PR. Comparen los números: ROC-AUC de 0,893 frente a PR-AUC de 0,719, con una referencia de azar de 0,084."},

    {"tipo": "codigo", "titulo": "Calibrar probabilidades",
     "subtitulo": "Naive Bayes sin calibrar contra calibración isotónica",
     "archivo": "2_calibracion.py",
     "codigo": """import numpy as np
from sklearn.calibration import (CalibratedClassifierCV,
                                 CalibrationDisplay, calibration_curve)
from sklearn.metrics import brier_score_loss
from sklearn.naive_bayes import GaussianNB

# Sigue del bloque anterior: X_tr, X_te, y_tr, y_te
p_nb = GaussianNB().fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
cal = CalibratedClassifierCV(GaussianNB(), method="isotonic", cv=5)
p_cal = cal.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]

for nombre, q in [("naive Bayes", p_nb), ("isotónica", p_cal)]:
    real, pred = calibration_curve(y_te, q, n_bins=10,
                                   strategy="uniform")
    print(nombre, f"Brier {brier_score_loss(y_te, q):.4f}")
    print("  predicho", np.round(pred, 2))
    print("  real    ", np.round(real, 2))

CalibrationDisplay.from_predictions(y_te, p_nb, n_bins=10,
                                    strategy="uniform")""",
     "explicacion": ["Naive Bayes: sobreconfiado", "Isotónica con 5 pliegues", "Brier: 0,055 → 0,049",
                     "Curva: real contra predicho"],
     "notas": "Naive Bayes supone independencia entre variables y por eso suele dar probabilidades demasiado extremas. CalibratedClassifierCV entrena el modelo en cuatro quintos de los datos y ajusta la calibración en el quinto restante, cinco veces, y promedia. El método isotónico es flexible y necesita bastantes datos; con pocos datos conviene sigmoid, que es la calibración de Platt. calibration_curve devuelve primero la proporción real y después la probabilidad predicha: es un error frecuente invertirlas."},

    {"tipo": "metricas", "titulo": "Qué obtuvimos",
     "subtitulo": "Mismo modelo, dos lecturas: ROC-AUC parece excelente; PR-AUC muestra lo que falta",
     "items": [
         {"valor": "0,893", "etiqueta": "ROC-AUC del bosque aleatorio"},
         {"valor": "0,719", "etiqueta": "PR-AUC (AP) del bosque aleatorio"},
         {"valor": "0,084", "etiqueta": "Prevalencia: PR-AUC del azar"},
         {"valor": "0,049", "etiqueta": "Brier del naive Bayes calibrado (0,055 sin calibrar)"},
     ],
     "imagen": "tableros",
     "notas": "El mismo bosque tiene ROC-AUC de 0,893 y PR-AUC de 0,719. Las dos son correctas, pero cuentan historias distintas: ROC-AUC está inflada por los miles de negativos fáciles, y PR-AUC refleja el trabajo con la clase que nos importa. Contra la referencia del azar, 0,084, el modelo es muy útil. La calibración bajó el Brier del naive Bayes en un 12 por ciento sin cambiar su capacidad de ordenar."},

    {"tipo": "codigo", "titulo": "Validación e intervalos",
     "subtitulo": "Pliegues estratificados, pliegues temporales y bootstrap",
     "archivo": "3_validacion.py",
     "codigo": """import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import (StratifiedKFold, TimeSeriesSplit,
                                     cross_val_score)

# Sigue de los bloques anteriores: X, y, y_te y p (bosque)
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
ap = cross_val_score(LogisticRegression(max_iter=1000), X, y,
                     cv=skf, scoring="average_precision")
print(f"AP por pliegue {np.round(ap, 3)}, media {ap.mean():.3f}")

tss = TimeSeriesSplit(n_splits=4)      # X ordenado por fecha
for tr, te in tss.split(X):
    print("entrena 0 a", tr.max(), "| prueba", te.min(), "a", te.max())

rng = np.random.default_rng(0)         # bootstrap sobre la prueba
aps = []
for _ in range(1000):
    i = rng.integers(0, len(y_te), len(y_te))
    aps.append(average_precision_score(y_te[i], p[i]))
print("IC 95 %:", np.percentile(aps, [2.5, 97.5]).round(3))""",
     "explicacion": ["Estratificada: 8 % en cada pliegue", "Temporal: siempre prueba con lo posterior",
                     "Bootstrap: 1.000 remuestreos", "IC 95 %: de 0,681 a 0,753"],
     "notas": "Primero, validación cruzada estratificada de una regresión logística: imprimimos la AP de cada pliegue, que va de 0,559 a 0,596, y su media, 0,577. Segundo, mostramos los índices de TimeSeriesSplit: cada pliegue entrena con todo lo anterior y prueba con el bloque siguiente. Estos datos sintéticos no tienen fecha; en su trabajo práctico ordenen por fecha antes de partir. Tercero, el bootstrap del AP del bosque sobre la prueba da un intervalo del 95 por ciento de 0,681 a 0,753."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Con 2 % de urgentes y sin umbral elegido, ¿qué métrica resume mejor al modelo?",
     "imagen": "pensando",
     "opciones": ["Exactitud", "ROC-AUC", "PR-AUC (precisión promedio)", "F1 con umbral 0,5"],
     "correcta": 2,
     "notas": "Con positivos muy raros, PR-AUC refleja cuánto le cuesta al modelo encontrar los urgentes sin llenarse de falsos positivos, y no depende de un umbral. La exactitud es inútil: decir siempre no urgente da 0,98. ROC-AUC no es incorrecta, pero los miles de negativos la inflan y puede ocultar una precisión pobre. F1 exige fijar un umbral, y 0,5 rara vez es el adecuado con este desbalance."},

    {"tipo": "cierre", "detalle": "Pruebas A/B, robustez, equidad, interpretabilidad y evaluación de LLMs",
     "notas": "La próxima clase seguimos con la unidad 6: evaluación en producción con pruebas A/B, robustez, métricas de equidad, interpretabilidad con SHAP y LIME, y evaluación de LLMs y del RAG. La Entrega 4 vence en la semana 12, después de esa clase: traigan la evaluación de su modelo con validación y calibración para completarla con lo de equidad y A/B."},
]
