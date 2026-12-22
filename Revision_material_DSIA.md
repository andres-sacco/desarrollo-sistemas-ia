# Revisión del material de Desarrollo de sistemas de IA

14 de diciembre de 2026. Actualizado el 22 de diciembre de 2026 al cronograma de 16 semanas.

> **Cómo leer las clases en este documento.** La revisión se hizo sobre el diseño de 18 semanas. Por eso S01 a S17 nombran los **módulos** de contenido (`generador/contenido/sNN.py`), no las semanas de la cursada. La cursada actual va del 08/03 al 25/06/2027 y tiene 16 semanas; la sección "Cambio de cronograma" explica qué cambió. Esta es la correspondencia:
>
> | Módulos | Semana | Módulos | Semana |
> | --- | --- | --- | --- |
> | S01 y S02 | 1 | S11 | 8 |
> | S03 | 2 | S12 | 9 |
> | S04 | 3 | S13 | 10 |
> | S05 | 4 | S14 | 11 |
> | S06 y S07 | 5 | S15 y S16 | 12 |
> | S08 y S09 | 6 | S17 (cierre y defensa) | 13 |
> | S10 (repaso y parcial 1) | 7 | Parcial 2 | 14 |
> |  |  | Recuperatorio | 16 |

Revisé el temario detallado, las 17 clases (desde `generador/contenido/sNN.py`, que coinciden en cantidad de diapositivas con los `.pptx`), el enunciado y la rúbrica del TP, los parciales A y B, el recuperatorio C y la clave de corrección. Comparé todo con los contenidos mínimos:

1. Diseño e implementación de sistemas inteligentes.
2. Arquitecturas de sistemas basados en conocimiento.
3. Integración de algoritmos de aprendizaje automático en entornos productivos.
4. Automatización de la toma de decisiones.
5. Evaluación de desempeño de modelos.
6. Introducción a sistemas adaptativos y autoajustables.

## Cambios aplicados

Se aplicaron las correcciones de prioridad alta:

- **A1.** La entrega 2 pasa a la semana 8 y la entrega 4, a la semana 15. Se actualizaron el temario, el enunciado del TP y las diapositivas de las semanas 3 a 8 y 12 a 15. *Con el cronograma de 16 semanas, la entrega 2 vence en la semana 6 y la entrega 4 en la semana 12: siguen venciendo después de la clase que enseña lo que piden.*
- **A2.** Se agregaron tres cuestionarios individuales de 30 minutos sobre las unidades 5, 6 y 7, en las semanas 13, 15 y 17, un recuperatorio integrador y la clave de corrección. La evaluación individual (40 % de la nota) pasa a combinar el parcial (70 %) y los cuestionarios (30 %). *Reemplazado: con el cronograma de 16 semanas, los cuestionarios se reemplazan por un parcial 2 sobre las unidades 5 a 7 (semana 14, temas D y E). La evaluación individual es el promedio de los dos parciales. Los cuestionarios quedan como práctica sin nota para el parcial 2, publicados después de las semanas 9, 11, 12 y 13; el recuperatorio de los cuestionarios pasó a ser un cuestionario integrador.*
- **A3.** Se agregó una semana 18 para los recuperatorios y la reentrega de la entrega 5 con una nueva defensa. Se actualizaron el temario, el enunciado, la rúbrica y las diapositivas de las semanas 1, 16 y 17. *Con el cronograma de 16 semanas, el recuperatorio de un parcial (tema C para el parcial 1, tema F para el parcial 2) y la reentrega de la entrega 5 son en la semana 16.*
- **A4.** Se descartó después de probar el código.

También se aplicaron las de prioridad media:

- **M1.** La S03 suma dos diapositivas (el algoritmo Rete y la verificación de la base de reglas) y la S05, una (arquitectura de pizarrón). El temario, el enunciado de la entrega 2 y la rúbrica piden verificar la base de reglas.
- **M2.** En los tres parciales, la red bayesiana pasa de 15 a 10 puntos y se agrega una parte C de 5 puntos con una consulta Cypher y un guardrail para un asistente con RAG. La clave, el temario y la diapositiva de repaso de la S10 están actualizados.
- **M3.** La S09 suma una diapositiva sobre etiquetas tardías y sesgadas, que la clave del ejercicio 4d ya esperaba.
- **M4.** Los temas A y B ahora también piden la partición temporal en el ejercicio 3b, como el tema C. La diferencia de dificultad del ejercicio 2A entre los temas A y B se mantiene: hay que medirla resolviéndolos con cronómetro.
- **M5.** Los tres parciales indican un tiempo sugerido por ejercicio. Falta que un docente los resuelva con cronómetro.
- **M6.** La S09 suma dos diapositivas de código (registro de cada pedido en JSON con un endpoint de métricas, y versionado de datos con DVC) y el laboratorio las incluye.
- **M7.** La S05 suma una diapositiva con tres formas de acceder a un LLM, y los laboratorios de la S05, la S12 y la S14 dicen qué hacer en clase y qué dejar de tarea.
- **M8.** La pregunta de MAPE-K de la S16 ahora coincide con el código del laboratorio.
- **M9.** El temario lista las herramientas que realmente se usan. La nueva carpeta `laboratorios/` tiene el código de cada laboratorio, los archivos de apoyo que faltaban (por ejemplo, el script que entrena el modelo de la API) y un `requirements.txt` con versiones fijadas. Todo el código corre sin errores con esas versiones.
- **M10.** La bibliografía suma un texto en castellano y textos de sistemas expertos, MLOps y sistemas autoadaptativos. Sigue sin verificar en la biblioteca.

Y las de prioridad baja:

- **B1.** La rúbrica agrega una regla de contribución individual: quien no tenga aportes propios en el historial de una entrega y no lo explique recibe la mitad de la nota del grupo.
- **B2.** La S02 suma una diapositiva con el calendario del AI Act, que incluye la postergación de las obligaciones de alto riesgo por el Digital Omnibus de 2026, y con la autoridad de control argentina. Las fechas salen de fuentes secundarias y conviene confirmarlas en el sitio oficial de la Comisión Europea.
- **B3.** Las tablas de las entregas 4 y 5 describen el nivel Bueno.
- **B4.** Hay un parcial de práctica resuelto sobre un caso nuevo (cajeros automáticos) y una guía de 30 preguntas tipo de la defensa.

## Veredicto general

> Es el veredicto del diagnóstico original, antes de aplicar los cambios.

El material se ajusta a los contenidos mínimos. Los seis temas tienen clases, laboratorio y una entrega del TP. El caso Conecta da continuidad a toda la cursada. Las cuentas de los parciales, de la clave y de las 39 preguntas de repaso son correctas. Las rúbricas suman 10 en cada entrega.

Los problemas están en tres lugares:

- **El calendario**: dos entregas vencen antes de la clase que enseña lo que piden.
- **La evaluación individual**: tres de los seis contenidos mínimos solo se evalúan en el TP grupal y en la defensa oral.
- **Detalles de ejecución**: un error en el código de un laboratorio, laboratorios muy cargados y algunos temas que el TP o el parcial piden sin que se hayan enseñado antes.

## Cobertura por contenido mínimo

Estado actual, con el cronograma de 16 semanas y los cambios aplicados:

| Contenido mínimo | Semanas | TP | Evaluación individual | Ajuste |
| --- | --- | --- | --- | --- |
| 1. Diseño e implementación | 1 y 13 | Entrega 1 | Parcial 1, ej. 1 | Completo |
| 2. Arquitecturas basadas en conocimiento | 2 a 4 | Entrega 2 | Parcial 1, ej. 2 (reglas, red bayesiana, Cypher y guardrail) | Completo. Rete, verificación de reglas y pizarrón se agregaron (M1) |
| 3. Aprendizaje automático en producción | 5 y 6 | Entregas 2 y 3 | Parcial 1, ej. 3 y 4 | Completo. Registros y DVC están en el laboratorio de la semana 6, como tarea (M6) |
| 4. Automatización de decisiones | 8 y 9 | Entrega 4 | Parcial 2 | Completo |
| 5. Evaluación de desempeño | 10 y 11 (y 5) | Entregas 2 y 4 | Parcial 2 (y parcial 1, ej. 3c) | Completo |
| 6. Sistemas adaptativos | 12 | Entrega 5 | Parcial 2 | Completo. La unidad 7 entra en una sola clase |

En el diagnóstico original, los contenidos 4 a 6 no tenían evaluación individual escrita (A2) y el parcial no evaluaba grafos ni RAG (M2).

## Mejoras por prioridad

> Esta sección es el diagnóstico original, sobre el diseño de 18 semanas. Las semanas que nombra son las de ese diseño. Lo que ya se aplicó está en "Cambios aplicados", y el estado con el cronograma actual está en "Cambio de cronograma".

### Prioridad alta: corregir antes de empezar la cursada

**A1. Las entregas 2 y 4 vencen antes de la clase que enseña lo que piden.**
El enunciado dice que cada entrega "se sube antes de las 23:59 del día anterior a la clase de la semana indicada".
- La entrega 2 (semana 7) pide experimentos en MLflow y el modelo en el registro, pero MLflow se enseña en el laboratorio de la S07. La diapositiva de la S07 dice "Hoy: Entrega 2".
- La entrega 4 (semana 14) pide equidad, robustez, plan A/B y evaluación de un RAG, que se enseñan en la S14. La diapositiva dice "Entrega 4: hoy".

Propuesta: pasar la entrega 2 a la semana 8 y la entrega 4 a la semana 15. La otra opción es que esas dos venzan al final de la semana indicada. Hay que actualizar el temario, el enunciado, la tabla de la S01 y las diapositivas de avance del TP (S06, S07, S08, S13, S14).

**A2. Tres contenidos mínimos no tienen evaluación individual escrita.**
El parcial cubre las unidades 1 a 4. Automatización de decisiones, evaluación de desempeño y sistemas adaptativos (unidades 5 a 7) solo se evalúan en el TP grupal y en las preguntas de la defensa. Un estudiante puede promocionar sin demostrar en forma individual que sabe calcular un umbral por costos, diseñar una prueba A/B o explicar un ciclo MAPE-K. Opciones, de mayor a menor efecto:
- Un segundo parcial corto (1 hora, semana 16) sobre las unidades 5 a 7, con un peso del 20 % sobre la nota final, que se resta del primer parcial.
- Un cuestionario individual en el aula al cierre de las semanas 12, 14 y 16, como requisito para promocionar.
- Como mínimo, una guía de preguntas de la defensa sobre las unidades 5 a 7, con un puntaje explícito en la rúbrica.

**A3. La semana 17 junta demasiadas cosas.**
El mismo día se hacen la entrega 5, la defensa oral de todos los grupos y el recuperatorio. La entrega 5 tiene que estar aprobada para aprobar el TP, pero las correcciones se devuelven en 7 días y no queda tiempo para reentregarla antes del cierre. Propuesta: tomar el recuperatorio en otra fecha (semana 16 o la semana siguiente a la 17) y fijar por escrito una fecha de reentrega de la entrega 5 antes del cierre de actas.

**A4. Descartada: el laboratorio de la S15 funciona.**
Había marcado como error `utils.Rolling(metrics.Accuracy, window_size=500)`. Al correrlo con river 0.27, el código original funciona y detecta la deriva en el reclamo 5.088. Pasar la clase es la forma actual de la API, y pasar una instancia está obsoleto. Queda la recomendación general: fijar las versiones de las librerías de los laboratorios y correr su código antes de cada cuatrimestre.

### Prioridad media: mejoran la calidad y la validez

**M1. Falta una clase sobre "arquitecturas" de sistemas basados en conocimiento.**
Las clases S03 a S05 cubren bien la representación, la inferencia, la incertidumbre, los grafos y el RAG. Pero el contenido mínimo habla de arquitecturas, y lo único arquitectónico es el diagrama del sistema experto y la tabla de arquitecturas híbridas. Conviene sumar, en la S03 o en la S05:
- arquitectura de pizarrón (blackboard) y shells de sistemas expertos;
- el algoritmo Rete como forma eficiente de hacer el emparejamiento;
- verificación y validación de una base de conocimiento: reglas redundantes, subsumidas, contradictorias o circulares, y cobertura.

**M2. El parcial no evalúa la S05 (grafos de conocimiento, arquitecturas híbridas, RAG, guardrails).**
Es una semana entera de la unidad 2, y el quiz de repaso le dedica una sola pregunta. Propuesta: agregar al ejercicio 2 un ítem de 5 puntos, por ejemplo ubicar un guardrail en un flujo híbrido dado o escribir una consulta Cypher o SPARQL simple, y bajar la parte de red bayesiana de 15 a 10 puntos.

**M3. La clave exige temas que no se enseñaron antes del parcial.**
En el ejercicio 4d, la clave de los temas A y B espera que se mencione el sesgo de selección en las etiquetas: solo se confirma el fraude de lo que se investiga y solo se observa el incumplimiento de los créditos aprobados ("reject inference"). Ninguna clase anterior a la semana 10 lo trata. Los bucles de retroalimentación recién aparecen en la S14. Hay dos salidas: agregar una diapositiva en la S09 o mover ese punto a "comentario que suma" en la clave.

**M4. Los temas A, B y C no son del todo equivalentes.**
- En el ejercicio 4a, el tema A deja elegir entre lote y tiempo real, mientras que el B ya fija el tiempo real.
- En el ejercicio 2A, el encadenamiento hacia atrás con retroceso y la crítica de diseño del tema B piden más que el encadenamiento hacia adelante del tema A.
- En el ejercicio 3b, el tema C agrega la partición temporal con los mismos 8 puntos (sin ella el máximo es 6), algo que no se exige en A ni en B.

Propuesta: que un docente resuelva los tres temas con cronómetro y ajustar las consignas hasta que los tiempos sean parecidos.

**M5. El parcial puede ser largo para 2 horas.**
Tiene 4 ejercicios y 15 ítems, e incluye reescribir un pipeline a mano y calcular tres probabilidades. Una regla práctica: un docente debería poder resolverlo en un tercio del tiempo, unos 40 minutos. Si tarda más, conviene recortar, por ejemplo unir 4c y 4d.

**M6. El TP pide cosas que ningún laboratorio practica.**
La entrega 3 pide logs estructurados de cada predicción, métricas del servicio (latencia, errores, pedidos) y datos versionados con DVC. La S09 menciona DVC y Prometheus en las notas, pero el laboratorio solo trabaja PSI, KS, pytest y CI. Propuesta: sumar 20 minutos al laboratorio de la S08 o de la S09 con un middleware de FastAPI que registre cada pedido en JSON, más `dvc init`, `dvc add` y `dvc push`, o dar una plantilla de repositorio que ya lo traiga.

**M7. Algunos laboratorios están muy cargados para 2 horas.**
- S05: grafo, TF-IDF, LLM y guardrail.
- S12: Q-learning y SHAP, dos temas sin relación entre sí.
- S14: auditoría con fairlearn, 20 preguntas de evaluación, recall@k y LLM como juez.

Propuesta: dar el código base completo y dejar en clase solo las partes que se completan, o pasar la mitad a tarea. Además, S05 y S14 necesitan acceso a un LLM. Hay que definir de antemano quién paga las claves de API o dar una alternativa local (un modelo chico con Ollama) o simulada, para que nadie quede afuera.

**M8. Inconsistencia en MAPE-K (S16).**
La pregunta de repaso dice que "Planificar" decide si se reentrena o se mantiene el modelo. En el código del laboratorio, `analizar` decide si hay que actuar y `ejecutar` decide si se publica el candidato. Hay que alinear la pregunta o el código para no confundir a quienes después lo implementan en la entrega 5.

**M9. Las herramientas del temario no coinciden con las que se usan.**
El temario lista PyTorch, pero ningún laboratorio lo usa (deep learning es solo teórico en la S07). En cambio, los laboratorios usan pgmpy, networkx, Optuna, SHAP, Gymnasium, fairlearn y river, que el temario no menciona. Propuesta: actualizar la fila de herramientas y publicar un `requirements.txt` de la cursada con las versiones fijadas.

**M10. La bibliografía está sin verificar y tiene huecos.**
El propio temario dice "Lista armada de memoria: conviene confirmar ediciones y disponibilidad en la biblioteca antes de publicarla". Además faltan:
- un texto de sistemas expertos, por ejemplo Giarratano y Riley, *Expert Systems: Principles and Programming*;
- un texto de MLOps, por ejemplo Kreuzberger et al., "Machine Learning Operations (MLOps): Overview, Definition, and Architecture", *IEEE Access*, 2023;
- uno de sistemas autoadaptativos, por ejemplo Weyns, *An Introduction to Self-adaptive Systems*, Wiley, 2020, o Salehie y Tahvildari, "Self-adaptive software: Landscape and research challenges", *ACM TAAS*, 2009.

Si la institución pide bibliografía en castellano, hay que sumar algún título. Conviene verificar todas las referencias antes de publicarlas.

### Prioridad baja: pulido

**B1. Hay detalles de la rúbrica que no coinciden con el enunciado.**
El enunciado de la entrega 2 pide al menos 10 reglas y la traza de explicación, y la rúbrica no lo menciona. Además, las entregas 1 a 4 no tienen un criterio de contribución individual, aunque el enunciado dice que se revisa el historial de Git. Conviene escribir qué pasa si un integrante no tiene commits.

**B2. Falta actualizar el AI Act.**
La diapositiva de la S02 da los niveles de riesgo, pero no el calendario de aplicación: prohibiciones desde febrero de 2025, modelos de propósito general desde agosto de 2025 y alto riesgo desde agosto de 2026 en adelante. Es relevante a fines de 2026. También se puede sumar el contexto argentino: la Agencia de Acceso a la Información Pública como autoridad de control de la Ley 25.326. Las fechas conviene verificarlas antes de actualizar la diapositiva.

**B3. La rúbrica no describe el nivel "Bueno".**
Dejarlo como "entre Excelente y Suficiente" genera diferencias entre correctores. Alcanza con una frase por criterio en las entregas de mayor peso (4 y 5).

**B4. El parcial y la defensa no tienen modelos de respuesta para estudiantes.**
Publicar un parcial de práctica resuelto (por ejemplo, una versión del tema C con otro caso) y una lista de preguntas tipo de la defensa reduce la ansiedad y mejora la calidad de las respuestas, sin revelar los temas reales.

## Lo que está bien y conviene mantener

- Un solo caso (Conecta) en todas las clases y un TP que recorre el mismo ciclo sobre un dominio propio.
- Un parcial con tres temas paralelos y una clave con puntaje por ítem, criterios de error arrastrado y respuestas alternativas válidas.
- Las fugas de datos del ejercicio 3 son distintas y van subiendo de gravedad (imputación, escalado, selección de variables). La clave lo explica.
- Una rúbrica con condiciones de desaprobación claras (fuga de datos, sistema que no corre, plagio) y una defensa con nota individual.
- Una política explícita sobre el uso de asistentes de IA.
- Notas del orador en todas las diapositivas y un generador que permite regenerar las clases.

## Notebooks de clase (agregado)

Cada semana con laboratorio (semanas 1 a 6 y 8 a 12) tiene tres notebooks Jupyter en `Desarrollo_sistemas_IA/notebooks/`, con el número de la semana (`semana01` a `semana12`). En las semanas 1, 5, 6 y 12 el notebook tiene dos partes, una por módulo:

- `demos/`: una demostración de 5 a 15 minutos para correr durante la teoría. Muestra un concepto nuevo, no repite el laboratorio, y trae preguntas para el curso.
- `guias/`: la guía del laboratorio para el estudiante, con 6 o 7 ejercicios para completar. Cada ejercicio tiene una celda de comprobación.
- `guias_resueltas/`: la misma guía con soluciones y salidas, solo para docentes.

Se generan con `generador/notebooks.py` desde `generador/cuadernos/sNN.py`, que conservan el número de módulo. Todos usan datos sintéticos y no necesitan red. Se ejecutaron todos sin fallas.

Correcciones al material encontradas al armarlos:

- **experta no funciona con Python 3.14**, la versión de los laboratorios: falla al importarla. durable_rules tampoco funciona. La S03 la nombraba como "la librería del laboratorio"; ahora el motor de reglas es propio y la diapositiva lo aclara. Se sacó experta del `requirements.txt`.
- **S08:** la API del laboratorio devuelve probabilidad 0,934 para el reclamo de ejemplo, no 0,933. Se corrigió la diapositiva y `comandos.txt`.
- **S11:** decía que la Entrega 4 era en la semana 14; se pasó a la semana 15, como en el resto del material. Con el cronograma de 16 semanas, es la semana 12.
- **Limitaciones de los notebooks** (por módulo):
  - S05 simula el LLM con una función y muestra en una celda de texto cómo hacer la llamada real.
  - S05 reemplaza SPARQL por un buscador de patrones en Python, porque rdflib no está en el entorno.
  - S09 muestra el versionado de datos con hashes en lugar de DVC.
  - S08 deja el Dockerfile y los comandos de Docker en una celda de texto.
- **S13:** en el ejercicio de costo-beneficio, los costos del modelo de la guía no son los mismos que muestra la diapositiva, que tiene conteos ilustrativos. La comprobación pide el orden, no el valor.

## Cambio de cronograma: 16 semanas (agregado)

La cursada pasó a 16 semanas, del 08/03 al 25/06/2027, con dos parciales y un recuperatorio. El detalle está en el cronograma del temario. Lo principal:

- **Cuatro semanas juntan dos módulos:** la 1 (S01 y S02), la 5 (S06 y S07), la 6 (S08 y S09) y la 12 (S15 y S16). En esas clases la teoría toma una selección de diapositivas de cada módulo, y el laboratorio integra los dos ejercicios. En la semana 6, los registros, `/metrics` y DVC quedan como tarea.
- **Evaluación individual:** parcial 1 en la semana 7 (unidades 1 a 4, temas A y B) y parcial 2 en la semana 14 (unidades 5 a 7, temas D y E), con el mismo peso. En la semana 16 se recupera uno de los dos (tema C o tema F). Los cuestionarios de A2 quedan como práctica sin nota.
- **Entregas del TP:** semanas 3, 6, 8, 12 y 13. Todas vencen después de la clase que enseña lo que piden, como pedía A1. La defensa es en la semana 13, y la reentrega de la entrega 5 con nueva defensa, en la semana 16.
- **Feriados:** cualquier día de cursada pierde al menos una clase por feriado en el período. La semana 15 no tiene clase fija y absorbe ese feriado.
- **Material numerado por semana:** las presentaciones (`clases/DSIA_S01` a `DSIA_S14`), los laboratorios (`laboratorios/semana01` a `semana12`) y los notebooks (`notebooks/*/semana01` a `semana12`). El contenido sigue en módulos (`generador/contenido/sNN.py` y `generador/cuadernos/sNN.py`), y `generador/cursada.py` arma cada semana.

Riesgos que deja el cambio:

- **La semana 1 queda cargada:** 21 diapositivas de teoría para 2 horas, porque tiene que cubrir todo lo que pide la entrega 1.
- **La unidad 7 se da en una sola clase**, y la semana 12 recorta olvido catastrófico y gradiente online. Conviene ver si alcanza para la entrega 5.
- **M7 se agrava en las semanas combinadas:** los laboratorios de las semanas 5, 6 y 12 integran dos ejercicios en 2 horas. Conviene probarlos con cronómetro.
- **El parcial 2 y el recuperatorio F** todavía no fueron resueltos con cronómetro por un docente, igual que pedía M5 para el parcial 1.
- **Falta confirmar el día de cursada.** De él dependen qué feriado cae y si se corre alguna clase.
