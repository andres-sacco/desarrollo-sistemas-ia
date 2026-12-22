# Desarrollo de sistemas de IA: temario detallado

Dec 14, 2026

## Fundamentación y objetivos

La materia recorre el ciclo completo de un sistema de IA: diseñarlo, construirlo con conocimiento y aprendizaje automático, llevarlo a producción, evaluarlo y mantenerlo adaptándose a los cambios.

| Dato | Propuesta |
| --- | --- |
| Período | Del 8 de marzo al 25 de junio de 2027: 16 semanas, una clase por semana |
| Carga horaria | 64 h: 16 semanas de 4 h (2 h de teoría y 2 h de laboratorio). Incluye 11 clases de contenido, una clase de cierre con la defensa del TP, 2 parciales, 1 recuperatorio y una semana sin clase que absorbe el feriado del día de cursada |
| Modalidad | Clases teórico-prácticas con laboratorio en Python |
| Evaluación | 2 parciales con 2 temas cada uno, 1 recuperatorio y 1 trabajo práctico integrador con 5 entregas |
| Herramientas | Python, pandas, scikit-learn, MLflow, FastAPI, Docker, Git y DVC; en laboratorios puntuales, pgmpy, networkx, Optuna, SHAP, Gymnasium, fairlearn y river. Las versiones probadas están en `laboratorios/requirements.txt` |
| Conocimientos previos | Programación, probabilidad y estadística, bases de datos |

Al finalizar la cursada, el estudiante podrá:

- Diseñar la arquitectura de un sistema inteligente a partir de requisitos y métricas de negocio.
- Representar conocimiento y razonar con reglas, ontologías y modelos probabilísticos.
- Integrar modelos de aprendizaje automático en un servicio productivo, reproducible y versionado.
- Automatizar decisiones con trazabilidad, explicabilidad y supervisión humana.
- Evaluar modelos y sistemas con métricas, experimentos y monitoreo en producción.
- Implementar mecanismos de adaptación y autoajuste frente a cambios en los datos.

## Cronograma semanal

La cursada va del 8 de marzo al 25 de junio de 2027: 16 semanas con una clase por semana. El parcial 1 cierra las unidades 1 a 4 en la semana 7 y el parcial 2 cierra las unidades 5 a 7 en la semana 14. El trabajo práctico avanza en paralelo con cinco entregas, cada una después de la clase que enseña lo que pide; la última tiene defensa oral en la semana 13. La semana 16 se reserva para el recuperatorio y la reentrega de la entrega 5.

Cuatro clases juntan dos temas en una sola jornada (semanas 1, 5, 6 y 12): en esas clases la teoría se reparte entre los dos temas y el laboratorio integra los dos ejercicios en uno.

Cualquier día de cursada pierde al menos un feriado en el período: miércoles 24/03, jueves 25/03 (Jueves Santo), viernes 26/03 (Viernes Santo) y 02/04, martes 25/05 o lunes 21/06 (Güemes, trasladado). La semana 15 no tiene clase fija y absorbe ese feriado: las clases de las semanas siguientes al feriado se corren una semana. Si la cursada es los lunes, el recuperatorio pasa a la semana 15, porque el 21/06 es feriado. Si es los viernes se pierden dos clases; en ese caso las semanas 8 y 9 se dictan juntas. Las fechas de la tabla son los lunes de cada semana; hay que confirmar también los días no laborables con fines turísticos que decrete el gobierno.

| Sem. | Semana del | Unidad | Tema | Laboratorio | Evaluación |
| --- | --- | --- | --- | --- | --- |
| 1 | 08/03 | 1 | Sistemas inteligentes, agentes y entornos; ciclo de vida de un proyecto de IA. Definición del problema, requisitos, métricas de negocio; ética y regulación | Entorno y repositorio del grupo; métricas de negocio y técnicas de Conecta |  |
| 2 | 15/03 | 2 | Representación del conocimiento: lógica, reglas, ontologías | Motor de reglas propio, con encadenamiento hacia adelante y hacia atrás |  |
| 3 | 22/03 | 2 | Inferencia y razonamiento bajo incertidumbre; redes bayesianas | Red bayesiana con pgmpy: inferencia exacta y por muestreo | Entrega 1 del TP |
| 4 | 29/03 | 2 | Grafos de conocimiento, arquitecturas híbridas y RAG | Asistente con grafo de conocimiento, recuperación y un LLM |  |
| 5 | 05/04 | 3 | Pipelines de datos e ingeniería de características. Selección de modelos, hiperparámetros, deep learning y modelos fundacionales | Pipeline sin fuga y cuatro modelos comparados en MLflow |  |
| 6 | 12/04 | 4 | Arquitecturas de despliegue; modelos como servicio (API, contenedores). MLOps: versionado, CI/CD, monitoreo, drift y reentrenamiento | API con FastAPI y Docker, monitor de deriva, pruebas y CI | Entrega 2 del TP |
| 7 | 19/04 | 1 a 4 | Parcial 1 |  | **Parcial 1** |
| 8 | 26/04 | 5 | Soporte a la decisión vs. decisión automatizada; reglas y optimización | Motor de decisión: umbral por costos, tabla de decisión y asignación con programación lineal | Entrega 3 del TP |
| 9 | 03/05 | 5 | Decisión secuencial: Markov y refuerzo; human-in-the-loop, explicabilidad y riesgo | Q-learning en FrozenLake; explicaciones con SHAP |  |
| 10 | 10/05 | 6 | Métricas de clasificación, regresión y ranking; validación y diseño de experimentos | Curvas ROC y PR, calibración, validación cruzada e intervalo bootstrap |  |
| 11 | 17/05 | 6 | Pruebas A/B, robustez, equidad, interpretabilidad y evaluación de LLMs | Auditoría de equidad con fairlearn y evaluación del asistente RAG |  |
| 12 | 24/05 | 7 | Aprendizaje online e incremental; concept drift. AutoML, agentes autónomos y arquitectura MAPE-K | Detector de deriva con river y lazo MAPE-K con Optuna | Entrega 4 del TP |
| 13 | 31/05 | 1 a 7 | Cierre de la cursada | Defensa oral del TP | Entrega 5 del TP y defensa |
| 14 | 07/06 | 5 a 7 | Parcial 2 |  | **Parcial 2** |
| 15 | 14/06 | | Sin clase fija: absorbe el feriado del día de cursada | | |
| 16 | 21/06 | | Recuperatorio | | Recuperatorio de un parcial y reentrega de la entrega 5 con nueva defensa |

## Laboratorios

Cada clase de contenido tiene 2 horas de laboratorio sobre Conecta, una empresa ficticia de telecomunicaciones que recibe reclamos y quiere priorizarlos. Los datos son sintéticos y se generan con semilla fija, así todos obtienen los mismos números. Cada laboratorio termina con el mismo ejercicio sobre el dominio del grupo, y eso alimenta la entrega del TP que corresponde. Las semanas 7, 13, 14, 15 y 16 no tienen laboratorio.

| Sem. | Laboratorio | Qué hace el estudiante | Herramientas | Entrega del TP |
| --- | --- | --- | --- | --- |
| 1 | Del entorno de trabajo a las primeras métricas | Crea el entorno virtual con dependencias fijadas y el repositorio del grupo; calcula métricas de negocio y técnicas de Conecta y compara accuracy con recall | Python, Git, pandas, scikit-learn | 1 |
| 2 | Motor de reglas propio | Escribe la base de reglas como datos, implementa encadenamiento hacia adelante y hacia atrás con traza, y lo prueba con pytest | Python, pytest | 2 |
| 3 | Red bayesiana de Conecta | Modela la red Lluvia → Falla de red → Corte reportado, la consulta por eliminación de variables, la compara con el cálculo a mano y estima por muestreo | pgmpy, NumPy | 2 |
| 4 | Asistente con grafo, recuperación y LLM | Carga tripletas en un grafo, recupera procedimientos con TF-IDF, arma el prompt, llama al LLM y agrega un guardrail de salida | networkx, scikit-learn, requests | 2 |
| 5 | Pipeline sin fuga y experimentos | Valida un `ColumnTransformer` con validación cruzada, mide cuánto infla el AUC una fuga y registra una referencia y tres candidatos en MLflow | pandas, scikit-learn, MLflow | 2 |
| 6 | Servir y operar el modelo | Expone el pipeline como API con contrato, la empaqueta en Docker, calcula PSI y KS, prueba el contrato y arma el workflow de CI. En casa: registro de pedidos, `/metrics` y DVC | FastAPI, Docker, pytest, DVC | 3 |
| 8 | Motor de decisión de punta a punta | Calcula el umbral óptimo por costos, teórico y empírico; codifica la tabla de decisión y asigna visitas a técnicos con programación lineal | scikit-learn, SciPy | 4 |
| 9 | Aprender una política y explicar una predicción | Entrena un agente con Q-learning en FrozenLake y explica con SHAP un modelo de boosting | Gymnasium, scikit-learn, SHAP | 4 |
| 10 | Evaluar un clasificador desbalanceado | Grafica ROC y PR, calibra probabilidades, valida con particiones estratificadas y temporales, y estima un intervalo bootstrap | scikit-learn, Matplotlib | 4 |
| 11 | Auditoría de equidad y del asistente RAG | Mide selección y TPR por zona con fairlearn, mide recall@k del recuperador y puntúa la fidelidad de las respuestas | pandas, fairlearn, LLM | 4 |
| 12 | Deriva y lazo de autoajuste | Detecta una deriva abrupta con ADWIN sobre un árbol de Hoeffding e implementa un lazo MAPE-K que reentrena con Optuna solo si mejora | river, Optuna, scikit-learn | 5 |

En las semanas 1, 5, 6 y 12 el laboratorio integra los ejercicios de los dos temas de la clase. El material de cada semana está en el repositorio de la cátedra, con el mismo número de semana:

- `laboratorios/semanaNN/`: el código de las diapositivas, listo para correr;
- `notebooks/guias/semanaNN_guia.ipynb`: la guía con ejercicios para completar, cada uno con una celda de comprobación;
- `notebooks/demos/` y `notebooks/guias_resueltas/`: la demostración de la teoría y la guía resuelta, solo para docentes.

## Contenidos por unidad

Cada unidad indica las semanas en que se dicta y lo que el estudiante debe lograr.

### Unidad 1. Fundamentos y diseño de sistemas inteligentes (semana 1)

Objetivo: formular un problema de IA con requisitos y métricas claras, y esbozar su arquitectura.

- **1.1 Sistemas inteligentes.** Agentes racionales; agentes reactivos, basados en modelo, en objetivos, en utilidad y de aprendizaje; propiedades de los entornos.
- **1.2 Ciclo de vida.** CRISP-DM y ciclo de MLOps; diferencias con el software tradicional; deuda técnica en sistemas de aprendizaje automático.
- **1.3 Definición del problema.** Cuándo conviene usar IA; requisitos funcionales y no funcionales (latencia, costo, privacidad); métricas de negocio frente a métricas técnicas.
- **1.4 Diseño de la arquitectura.** Componentes de datos, modelo, servicio y monitoreo; patrones de arquitectura; documentación con diagramas C4 y registros de decisiones de arquitectura (ADR).
- **1.5 IA responsable.** Sesgos, privacidad y protección de datos personales (Ley 25.326 de Argentina); el AI Act europeo como marco de referencia, con su calendario de aplicación (incluida la postergación de las obligaciones de alto riesgo por el Digital Omnibus de 2026); la Agencia de Acceso a la Información Pública como autoridad de control en Argentina.

### Unidad 2. Sistemas basados en conocimiento (semanas 2 a 4)

Objetivo: construir un componente que razone con conocimiento explícito, también bajo incertidumbre, y combinarlo con modelos de aprendizaje.

- **2.1 Representación del conocimiento.** Lógica proposicional y de primer orden; reglas de producción, marcos y redes semánticas; ontologías con RDF y OWL.
- **2.2 Sistemas expertos.** Arquitectura: base de conocimiento, memoria de trabajo, motor de inferencia y shells (CLIPS, Drools); encadenamiento hacia adelante y hacia atrás; resolución de conflictos y algoritmo Rete; explicación del razonamiento; adquisición del conocimiento; verificación y validación de la base de reglas (redundancia, subsunción, contradicción, circularidad, cobertura).
- **2.3 Razonamiento bajo incertidumbre.** Regla de Bayes; redes bayesianas con inferencia exacta y aproximada; factores de certeza y lógica difusa (introducción).
- **2.4 Grafos de conocimiento.** Modelado y consulta con SPARQL y Cypher; construcción a partir de texto.
- **2.5 Arquitecturas híbridas.** Arquitectura de pizarrón; reglas más aprendizaje automático; enfoques neuro-simbólicos; recuperación aumentada con LLMs (RAG) sobre una base de conocimiento; barandas de seguridad (guardrails) basadas en reglas.

### Unidad 3. Aprendizaje automático aplicado (semana 5)

Objetivo: construir y comparar modelos de manera reproducible dentro de un pipeline.

- **3.1 Repaso.** Aprendizaje supervisado, no supervisado y por refuerzo; compromiso entre sesgo y varianza.
- **3.2 Pipelines de datos.** Limpieza, imputación, codificación y escalado; prevención de fuga de datos (data leakage).
- **3.3 Ingeniería de características.** Construcción y selección de variables; representaciones (embeddings).
- **3.4 Selección de modelos.** Árboles y ensambles (random forest, gradient boosting); regularización; búsqueda de hiperparámetros (grilla, aleatoria y bayesiana).
- **3.5 Deep learning y modelos fundacionales.** Redes neuronales; aprendizaje por transferencia y ajuste fino; uso de modelos preentrenados mediante API.
- **3.6 Reproducibilidad.** Semillas, entornos, y seguimiento de experimentos con MLflow.

### Unidad 4. Integración en entornos productivos (semana 6)

Objetivo: poner un modelo en producción como servicio versionado y monitoreado.

- **4.1 Patrones de despliegue.** Lote, tiempo real, streaming y borde (edge); compromisos entre latencia, costo y complejidad.
- **4.2 Modelos como servicio.** APIs REST; serialización (pickle, ONNX); contratos de entrada y salida con validación (Pydantic).
- **4.3 Contenedores.** Docker; conceptos de orquestación con Kubernetes.
- **4.4 MLOps.** Versionado de código, datos (DVC) y modelos; registro de modelos; CI/CD para aprendizaje automático; almacenes de características (feature stores).
- **4.5 Monitoreo.** Métricas del servicio y de la calidad de los datos; deriva de datos y de concepto; alertas; estrategias de reentrenamiento; despliegues canary y en sombra.
- **4.6 Seguridad y costos.** Gestión de secretos, escalado y costo por predicción.

### Unidad 5. Automatización de la toma de decisiones (semanas 8 y 9)

Objetivo: automatizar una decisión con límites de riesgo, supervisión humana y trazabilidad.

- **5.1 Niveles de autonomía.** Soporte a la decisión frente a decisión automatizada; criterios para elegir el nivel.
- **5.2 Reglas y costos.** Motores de reglas y tablas de decisión; umbrales óptimos según la matriz de costos de los errores.
- **5.3 Optimización.** Programación lineal y heurísticas aplicadas a asignación y ruteo (introducción).
- **5.4 Decisión secuencial.** Procesos de decisión de Markov y políticas; Q-learning; bandits contextuales y el dilema entre exploración y explotación.
- **5.5 Humano en el circuito.** Umbrales de confianza, escalamiento a una persona y revisión de casos.
- **5.6 Explicabilidad y auditoría.** Registro de cada decisión, explicaciones con SHAP, responsabilidad y gestión de riesgo.

### Unidad 6. Evaluación de desempeño de modelos (semanas 10 y 11)

Objetivo: elegir métricas y diseñar experimentos que sostengan una conclusión sobre el modelo y sobre el sistema.

- **6.1 Métricas.** Clasificación (precisión, exhaustividad, F1, ROC-AUC, PR-AUC); regresión (MAE, RMSE, R²); ranking (NDCG, MAP); generación de texto (BLEU, ROUGE y sus límites).
- **6.2 Diseño de experimentos.** Particiones, validación cruzada y validación temporal; intervalos de confianza y pruebas de significancia.
- **6.3 Calibración y umbrales.** Curvas de calibración; análisis costo-beneficio.
- **6.4 Evaluación en producción.** Pruebas A/B, modo sombra, métricas de negocio y bucles de retroalimentación.
- **6.5 Robustez, equidad e interpretabilidad.** Pruebas de robustez; paridad demográfica e igualdad de oportunidades; SHAP y LIME.
- **6.6 Evaluación de LLMs y RAG.** Benchmarks, LLM como juez y sus límites, evaluación humana; fidelidad y relevancia del contexto recuperado.

### Unidad 7. Sistemas adaptativos y autoajustables (semana 12)

Objetivo: diseñar un ciclo que detecte cambios y ajuste el sistema con control.

- **7.1 Sistemas adaptativos.** Lazos de retroalimentación y autoajuste; riesgos de adaptarse sin supervisión.
- **7.2 Aprendizaje online e incremental.** Descenso por gradiente online; árboles de Hoeffding; olvido catastrófico (introducción).
- **7.3 Deriva de concepto.** Tipos (abrupta, gradual y recurrente); detectores DDM, ADWIN y Page-Hinkley; ventanas deslizantes.
- **7.4 AutoML.** Búsqueda automática de modelos e hiperparámetros con herramientas como Optuna; costos y límites.
- **7.5 Agentes autónomos y sistemas multiagente.** Planificación, uso de herramientas, coordinación y riesgos.
- **7.6 Arquitectura MAPE-K.** Monitorear, analizar, planificar y ejecutar sobre una base de conocimiento compartida.

## Parcial 1

El parcial 1 se toma en la semana 7, es individual y escrito, dura 2 horas y cubre las unidades 1 a 4. Se rinde en dos temas, A y B: tienen la misma estructura, el mismo puntaje y el mismo nivel de dificultad, y cambian el caso de aplicación para que los estudiantes de filas contiguas no resuelvan lo mismo. Se permite una hoja de fórmulas propia. Aprueba con 60 de 100 puntos.

| Ejercicio | Unidad | Tema A: detección de fraude en reclamos de seguros | Tema B: otorgamiento de microcréditos | Puntos |
| --- | --- | --- | --- | --- |
| 1. Diseño del sistema | 1 | Definir el objetivo, dos métricas de negocio, dos métricas técnicas y dos requisitos no funcionales; señalar un riesgo de sesgo y cómo mitigarlo | Mismas consignas aplicadas a la decisión de otorgar o rechazar un crédito | 20 |
| 2. Conocimiento y razonamiento | 2 | Con cinco reglas de producción y un conjunto de hechos, aplicar encadenamiento hacia adelante; con una red bayesiana de tres nodos dada, calcular la probabilidad de fraude dada la evidencia; escribir una consulta Cypher sobre un grafo de reclamos y diseñar un guardrail para un asistente con RAG | Con cinco reglas y una meta, aplicar encadenamiento hacia atrás; con una red bayesiana de tres nodos dada, calcular la probabilidad de incumplimiento dada la evidencia; escribir una consulta Cypher sobre un grafo de solicitudes y diseñar un guardrail para un asistente con RAG | 30 |
| 3. Aprendizaje automático aplicado | 3 | En un pipeline dado, detectar la fuga de datos (la imputación se calcula antes de partir los datos) y corregirla, con la partición adecuada para datos fechados; elegir entre dos modelos según los resultados de validación cruzada y justificar | En un pipeline dado, detectar la fuga de datos (el escalado usa estadísticas de todo el conjunto) y corregirla, con la partición adecuada para datos fechados; elegir entre dos modelos según los resultados de validación cruzada y justificar | 25 |
| 4. Puesta en producción | 4 | Elegir el patrón de despliegue (lote o tiempo real), definir el contrato de la API, qué monitorear y cuándo reentrenar | Mismas consignas para un servicio que responde en el momento de la solicitud de crédito | 25 |

Criterios de corrección: precisión conceptual, justificación de las decisiones de diseño y corrección de los cálculos. En los ejercicios 1 y 4 se valora más el fundamento que la respuesta única.

## Parcial 2

El parcial 2 se toma en la semana 14, es individual y escrito, dura 2 horas y cubre las unidades 5 a 7. Reemplaza a los tres cuestionarios cortos del diseño anterior, que quedan como práctica sin nota: el de la unidad 5 se publica después de la semana 9, el de la unidad 6 después de la 11, el de la unidad 7 después de la 12 y uno integrador después de la 13. Se rinde en dos temas, D y E, con las mismas reglas que el parcial 1: misma estructura, mismo puntaje, mismo nivel de dificultad y casos de aplicación distintos. Se permite la misma hoja de fórmulas. Aprueba con 60 de 100 puntos.

| Ejercicio | Unidad | Consigna | Puntos |
| --- | --- | --- | --- |
| 1. Automatización de la decisión | 5 | Con una matriz de costos dada, calcular el umbral óptimo y definir la banda de escalamiento a una persona; completar una actualización de Q-learning; diseñar el registro de una decisión con su explicación SHAP | 35 |
| 2. Evaluación del modelo y del sistema | 6 | Calcular métricas de clasificación a partir de una matriz de confusión; comparar la equidad entre dos grupos; diseñar una prueba A/B con su métrica principal, sus métricas de resguardo y su criterio de decisión | 35 |
| 3. Adaptación | 7 | Identificar el tipo de deriva en un caso; elegir un detector y justificarlo; completar un ciclo MAPE-K con los controles que evitan adaptarse sin supervisión | 30 |

Criterios de corrección: los mismos del parcial 1. En los ejercicios de diseño se valora más el fundamento que la respuesta única.

## Recuperatorio

El recuperatorio se toma en la semana 16, dura 2 horas y permite recuperar uno de los dos parciales: el desaprobado o el ausente. Quien desapruebe o no rinda los dos parciales recupera uno solo y no regulariza la evaluación individual. Cada parcial se recupera con un tema distinto de los dos que se tomaron: tema C para el parcial 1 y tema F para el parcial 2. La nota del recuperatorio reemplaza a la del parcial recuperado.

## Trabajo práctico integrador

En grupos de 2 o 3 personas, los estudiantes construyen a lo largo de la cursada un sistema de IA completo sobre un dominio que eligen y que el docente aprueba en la primera entrega (por ejemplo, con datos públicos de datos.gob.ar, Kaggle o el repositorio UCI). El sistema combina un componente de conocimiento con un modelo de aprendizaje automático, se despliega como servicio, decide de forma automatizada con supervisión humana, se evalúa y se adapta a los cambios en los datos. Cada entrega se apoya en la anterior y se sube a un repositorio Git en el que deben figurar los aportes de todos los integrantes.

| Entrega | Semana | Qué se entrega | Unidades | Peso en el TP |
| --- | --- | --- | --- | --- |
| 1. Propuesta y diseño | 3 | Informe de 4 a 6 páginas con el problema, los requisitos, las métricas de negocio y técnicas, los datos disponibles, la arquitectura propuesta (diagrama C4) y los riesgos éticos; repositorio creado | 1 | 10% |
| 2. Conocimiento y modelo base | 6 | Base de conocimiento (reglas u ontología) o red bayesiana; pipeline de datos sin fuga; modelo de referencia y al menos tres modelos candidatos comparados, con experimentos registrados en MLflow; informe corto de resultados | 2 y 3 | 20% |
| 3. Servicio en producción | 8 | API en un contenedor Docker que sirve el modelo registrado; contrato de entrada y salida validado; pruebas automáticas; CI básico; datos y modelos versionados; logs y métricas del servicio | 4 | 20% |
| 4. Decisión y evaluación | 12 | Motor de decisión automatizada con umbrales según la matriz de costos, escalamiento a una persona y registro de cada decisión con su explicación (SHAP); evaluación completa con validación, calibración, equidad y un plan de prueba A/B | 5 y 6 | 20% |
| 5. Adaptación y cierre | 13 | Detección de deriva sobre datos simulados y ciclo de reentrenamiento o autoajuste siguiendo MAPE-K; informe final; demostración y defensa oral de 15 minutos con preguntas individuales | 7 y todas | 30% |

Criterios comunes de evaluación:

- Funcionamiento: el sistema corre desde cero siguiendo el README y reproduce los resultados informados.
- Calidad técnica: decisiones de diseño justificadas, código claro y probado, ausencia de fuga de datos.
- Evaluación: las conclusiones se sostienen con métricas y experimentos bien diseñados.
- Responsabilidad: se analizan sesgos, riesgos y límites del sistema.
- Comunicación: informe claro y defensa individual coherente con lo entregado.

Cada entrega vence el día anterior a la clase de la semana indicada, siempre después de la clase que enseña lo que pide, y se devuelve con correcciones en los 7 días siguientes. Una entrega no aprobada puede reentregarse una vez, con un tope del 80% del puntaje de esa entrega. La entrega 5 se califica al terminar la defensa de la semana 13; si no se aprueba, se reentrega y se defiende de nuevo en la semana 16, antes del cierre de actas.

## Régimen de evaluación y aprobación

La nota final se compone de un 40% de la evaluación individual y un 60% del trabajo práctico, y se ajusta a las reglas de cada institución. La evaluación individual es el promedio de los dos parciales (50% cada uno).

| Instancia | Peso | Condición |
| --- | --- | --- |
| Evaluación individual: parcial 1 (temas A y B) y parcial 2 (temas D y E) | 40% (parcial 1 20% y parcial 2 20%) | Cada parcial con 4 o más (60 de 100 puntos); se puede recuperar un parcial en la semana 16 |
| Trabajo práctico (5 entregas y defensa) | 60% | 4 o más sobre 10 en el promedio ponderado de las entregas; la entrega 5 debe estar aprobada |
| Asistencia |  | 75% de las clases de laboratorio |

Se promociona la materia sin examen final con 7 o más tanto en la evaluación individual como en el trabajo práctico. Con notas de 4 a 6,99 en alguna de las dos instancias se rinde un examen final oral sobre los contenidos de las siete unidades y una discusión del trabajo práctico.

## Bibliografía sugerida

Lista armada de memoria: conviene confirmar ediciones, datos de publicación y disponibilidad en la biblioteca antes de publicarla.

Básica:

- Russell, S. y Norvig, P. *Artificial Intelligence: A Modern Approach*, 4.ª ed., Pearson, 2020.
- Huyen, C. *Designing Machine Learning Systems*, O'Reilly, 2022.
- Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*, 3.ª ed., O'Reilly, 2022.

En castellano:

- Russell, S. y Norvig, P. *Inteligencia artificial: un enfoque moderno*, 2.ª ed., Pearson Prentice Hall, 2004. Es la traducción de una edición anterior; sirve para las unidades 1, 2 y 5.

Complementaria:

- Giarratano, J. y Riley, G. *Expert Systems: Principles and Programming*, 4.ª ed., Thomson Course Technology, 2005.
- Koller, D. y Friedman, N. *Probabilistic Graphical Models*, MIT Press, 2009.
- Sutton, R. y Barto, A. *Reinforcement Learning: An Introduction*, 2.ª ed., MIT Press, 2018.
- Molnar, C. *Interpretable Machine Learning* (libro de acceso libre).
- Barocas, S., Hardt, M. y Narayanan, A. *Fairness and Machine Learning*, MIT Press, 2023 (acceso libre).
- Hogan, A. et al. "Knowledge Graphs", *ACM Computing Surveys*, 2021.
- Sculley, D. et al. "Hidden Technical Debt in Machine Learning Systems", *NeurIPS*, 2015.
- Kreuzberger, D., Kühl, N. y Hirschl, S. "Machine Learning Operations (MLOps): Overview, Definition, and Architecture", *IEEE Access*, 2023.
- Gama, J. et al. "A Survey on Concept Drift Adaptation", *ACM Computing Surveys*, 2014.
- Kephart, J. y Chess, D. "The Vision of Autonomic Computing", *IEEE Computer*, 2003.
- Salehie, M. y Tahvildari, L. "Self-adaptive software: Landscape and research challenges", *ACM Transactions on Autonomous and Adaptive Systems*, 2009.
- Weyns, D. *An Introduction to Self-adaptive Systems: A Contemporary Software Engineering Perspective*, Wiley, 2020.
- Lewis, P. et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", *NeurIPS*, 2020.
