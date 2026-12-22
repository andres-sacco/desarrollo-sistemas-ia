# Desarrollo de sistemas de IA: clave de corrección del parcial 2 y su recuperatorio

Documento para el equipo docente. No se entrega a los estudiantes.

## Criterios generales

- Se corrigen la precisión conceptual, la justificación de las decisiones de diseño y la corrección de los cálculos.
- En los ítems de criterio (franja de revisión, equidad, prueba A/B, elección del detector, MAPE-K y controles), una respuesta distinta de la sugerida recibe el puntaje completo si está bien justificada con los datos del caso.
- En los cálculos, un error aritmético con el planteo correcto pierde como máximo la mitad del puntaje del ítem. Un resultado sin desarrollo recibe como máximo la mitad.
- Un error arrastrado de un ítem anterior no se penaliza de nuevo si el planteo del ítem siguiente es correcto.
- Se aprueba con 60 de 100 puntos. Equivalencia sugerida a la escala de 1 a 10, la misma del parcial 1: 60 = 4; 70 = 5; 76 = 6; 82 = 7; 88 = 8; 94 = 9; 100 = 10.
- El recuperatorio (tema F) tiene la misma estructura y el mismo puntaje que los temas D y E, y se corrige con los mismos criterios. Sus resultados están en la última sección.
- Los dos temas tienen la misma estructura y el mismo puntaje por ítem. Cambian los números y, en dos lugares, la conclusión: en la parte B de equidad (en el tema D falla la paridad demográfica; en el tema E falla la igualdad de oportunidades) y en el ítem 3 b) (en el tema D la hoja no se divide; en el tema E sí).

## Ejercicio 1. Automatización de la decisión (35 puntos)

### a) Umbral por costos (6 puntos)

2 puntos por cada expresión de costo esperado y 2 por el umbral.

- **Tema D.** Ofrecer: (1 − p) × 6.000. No ofrecer: p × 24.000. Conviene ofrecer cuando p > 6.000 / (6.000 + 24.000) = **0,200**.
- **Tema E.** Contactar: (1 − p) × 18.000. No contactar: p × 42.000. Conviene contactar cuando p > 18.000 / (18.000 + 42.000) = **0,300**.

### b) Costo esperado de tres casos (4 puntos)

1 punto por caso y 1 por las decisiones coherentes con el umbral.

| Tema | p | Actuar | No actuar | Decisión |
| --- | --- | --- | --- | --- |
| D | 0,10 | 5.400 | 2.400 | No ofrecer |
| D | 0,30 | 4.200 | 7.200 | Ofrecer |
| D | 0,55 | 2.700 | 13.200 | Ofrecer |
| E | 0,15 | 15.300 | 6.300 | No contactar |
| E | 0,35 | 11.700 | 14.700 | Contactar |
| E | 0,70 | 5.400 | 29.400 | Contactar |

### c) Humano en el circuito (8 puntos)

Distribución: volumen y horas (2), franja que entra en la capacidad (2), justificación con el umbral de a) (2), riesgo y control (2).

- **Tema D.** Con la política propuesta se revisan 9.000 + 7.000 = **16.000 casos por mes**, que son 16.000 / 40 = **400 horas**. La capacidad es 3 × 80 = 240 horas, es decir, 9.600 casos. Los clientes con 0,10 ≤ p < 0,20 están por debajo del umbral de costo, así que no ofrecerles el descuento en forma automática es la decisión de menor costo esperado. Se revisa solo la franja 0,20 ≤ p < 0,50: 7.000 casos y 175 horas. Las 65 horas que sobran (unos 2.600 casos) se pueden usar para auditar una muestra al azar de las decisiones automáticas. Se acepta también subir el límite inferior de la oferta automática (por ejemplo, revisar entre 0,20 y 0,40) si se justifica con el costo.
- **Tema E.** Con la política propuesta se revisan 900 + 800 = **1.700 casos por semana**, que son 1.700 / 20 = **85 horas**. La capacidad es 4 × 10 = 40 horas, es decir, 800 casos. Los estudiantes con 0,15 ≤ p < 0,30 están por debajo del umbral de costo, así que no contactarlos es la decisión de menor costo esperado. Se revisa solo la franja 0,30 ≤ p < 0,60: 800 casos y exactamente 40 horas. Como no queda capacidad para auditar, una respuesta completa lo advierte y propone, por ejemplo, bajar el límite de contacto automático a 0,55 para liberar horas de auditoría.
- **Riesgo y control (los dos temas).** Sesgo de automatización: la persona acepta la sugerencia del sistema sin revisarla. Controles: no mostrar la sugerencia antes de que la persona opine, medir la tasa de coincidencia, auditar una muestra de las revisiones o poner un tope de casos por turno para evitar la fatiga. También vale el criterio dispar entre revisores, con una guía de revisión y la medición del acuerdo entre ellos.

### d) Q-learning (6 puntos)

Fórmula (2), resultado (2), interpretación de γ (2).

Q(s, a) ← Q(s, a) + α [r + γ max Q(s', a') − Q(s, a)].

- **Tema D.** 1,5 + 0,2 × (2 + 0,9 × 4,0 − 1,5) = 1,5 + 0,2 × 4,1 = **2,320**.
- **Tema E.** 3,0 + 0,4 × (−1 + 0,8 × 2,5 − 3,0) = 3,0 + 0,4 × (−2,0) = **2,200**.
- γ es el factor de descuento: cuánto pesan las recompensas futuras frente a la inmediata. En el tema D, un γ alto valora que el cliente siga meses después del contacto y no solo que acepte la oferta hoy. En el tema E, valora que el estudiante siga cursando hasta el final del cuatrimestre y no solo que responda el primer mensaje.

### e) SHAP (6 puntos)

Log-odds y probabilidad (3), decisión según el umbral y la franja (1,5), equidad (1,5).

- **Tema D.** Log-odds: −2,2 + 0,9 + 0,6 − 0,4 + 0,3 = **−0,800**. Probabilidad: 1 / (1 + e^0,8) = **0,310**. Como 0,310 > 0,200, según el umbral **conviene ofrecer el descuento**. Con la franja 0,20–0,50, el caso **va a revisión de un ejecutivo**. Equidad: `mayor_de_65` usa directamente la edad, un atributo sensible. Hay que revisar si aporta información legítima (por ejemplo, otro patrón de uso) o si reproduce un trato distinto por edad, y medir el desempeño por grupo, que es lo que pide el ejercicio 2.
- **Tema E.** Log-odds: −1,6 + 1,1 + 0,4 + 0,2 − 0,7 = **−0,600**. Probabilidad: 1 / (1 + e^0,6) = **0,354**. Como 0,354 > 0,300, según el umbral **conviene contactarlo**. Con la franja 0,30–0,60, el caso **va a revisión de un tutor**. Equidad: `trabaja_mas_de_30_horas` describe una condición socioeconómica. Aquí la acción es un apoyo, así que usarla puede ayudar, pero hay que verificar que el modelo no deje sin contacto a quienes trabajan y abandonan, que es lo que muestra el ejercicio 2.
- Se acepta como variable a revisar cualquier otra con un argumento concreto de sustituto de un atributo sensible.

### f) Registro de decisiones (5 puntos)

0,6 por cada dato (3) y 2 por explicar para qué sirve uno.

Datos válidos: identificador y fecha, entrada usada, versión del modelo, probabilidad, umbral o franja vigente, decisión tomada, explicación (aportes SHAP principales), si intervino una persona, quién y qué decidió, y el resultado real cuando se conoce. Ejemplos de uso: la versión del modelo y el umbral permiten reproducir la decisión ante un reclamo; el resultado real permite medir el desempeño y reentrenar; la intervención humana permite medir la tasa de coincidencia y detectar sesgo de automatización.

## Ejercicio 2. Evaluación del modelo y del sistema (35 puntos)

### Parte A. Métricas (14 puntos)

- a) Matriz de confusión (4 puntos, 1 por celda):

| Tema | VP | FP | FN | VN |
| --- | --- | --- | --- | --- |
| D | 210 | 190 | 90 | 1.510 |
| E | 175 | 125 | 75 | 1.125 |

- b) 1,5 puntos por métrica:

| Tema | Precisión | Exhaustividad | F1 | Exactitud |
| --- | --- | --- | --- | --- |
| D | 210 / 400 = **0,525** | 210 / 300 = **0,700** | 2 × 210 / (2 × 210 + 190 + 90) = **0,600** | 1.720 / 2.000 = **0,860** |
| E | 175 / 300 = **0,583** | 175 / 250 = **0,700** | 2 × 175 / (2 × 175 + 125 + 75) = **0,636** | 1.300 / 1.500 = **0,867** |

- c) Exactitud del modelo trivial (2): tema D, 1.700 / 2.000 = **0,850**; tema E, 1.250 / 1.500 = **0,833**. En los dos casos es casi igual a la del modelo, sin detectar ningún positivo. Métrica para comparar (2): la PR-AUC (precisión promedio), porque resume todos los umbrales y se concentra en la clase positiva, que es la minoritaria. La ROC-AUC es aceptable si se aclara que, con clases desbalanceadas, puede dar una imagen optimista.

### Parte B. Equidad (12 puntos)

- a) 2 puntos por tasa, con los dos grupos:

| Tema | Grupo | Tasa de selección | Tasa de verdaderos positivos | Tasa de falsos positivos |
| --- | --- | --- | --- | --- |
| D | 65 años o más | 100 / 400 = 0,250 | 40 / 60 = 0,667 | 60 / 340 = 0,176 |
| D | Menos de 65 | 300 / 1.600 = 0,188 | 170 / 240 = 0,708 | 130 / 1.360 = 0,096 |
| E | Trabaja más de 30 h | 100 / 500 = 0,200 | 75 / 125 = 0,600 | 25 / 375 = 0,067 |
| E | No trabaja o menos | 200 / 1.000 = 0,200 | 100 / 125 = 0,800 | 100 / 875 = 0,114 |

- b) Diagnóstico de los dos criterios (2), elección justificada (2), interpretación de la tasa pedida y medida (2).
  - **Tema D.** No hay paridad demográfica (0,250 frente a 0,188). La igualdad de oportunidades se cumple en forma aproximada (0,667 frente a 0,708, una diferencia de 0,041). Como ser marcado es recibir un beneficio, el criterio adecuado es la igualdad de oportunidades: los clientes que se van a ir tienen que tener la misma chance de recibir la oferta en los dos grupos. Las tasas base son iguales (60 / 400 = 240 / 1.600 = 0,150), así que la diferencia en la selección viene de los falsos positivos: los mayores de 65 reciben casi el doble de descuentos innecesarios (0,176 frente a 0,096). Eso no los perjudica a ellos, pero le cuesta dinero a la empresa y muestra que el modelo discrimina peor en ese grupo. Medidas válidas: revisar las variables del grupo (por ejemplo, `mayor_de_65` y sus sustitutos), recalibrar por grupo, mirar también la igualdad de probabilidades (equalized odds) o vigilar la diferencia como métrica de monitoreo.
  - **Tema E.** Hay paridad demográfica (0,200 en los dos grupos), pero no igualdad de oportunidades (0,600 frente a 0,800). Como ser marcado es recibir apoyo, el criterio adecuado es la igualdad de oportunidades: la paridad demográfica se cumple y aun así esconde el problema. La diferencia en la tasa de verdaderos positivos significa que 2 de cada 5 estudiantes que trabajan y abandonan no reciben el contacto, contra 1 de cada 5 en el otro grupo: el sistema le da menos apoyo justo al grupo con más abandono (tasa base 0,250 frente a 0,125). Medidas válidas: un umbral más bajo para ese grupo, si la institución lo admite, revisar qué variables pierden señal en quienes trabajan (por ejemplo, la inactividad en el campus puede deberse a falta de tiempo y no a desinterés), sumar variables más informativas o reservar capacidad de tutoría para ese grupo.
  - En los dos temas se acepta elegir la igualdad de probabilidades (equalized odds) si se justifica.

### Parte C. Prueba A/B (9 puntos)

- a) Tamaño de muestra (2,5) y duración justificada (2,5).
  - **Tema D.** n = 7,84 × (0,05 × 0,95 + 0,04 × 0,96) / 0,01² = 7,84 × 0,0859 / 0,0001 = **6.735 clientes por grupo** (se redondea hacia arriba). Con 600 por día se completan en 6.735 / 600 = 11,2, es decir, **12 días**. Conviene inscribir durante **2 semanas completas** para cubrir el ciclo semanal, y el resultado se conoce **30 días después** del último ingreso: unos 44 días en total.
  - **Tema E.** n = 7,84 × (0,20 × 0,80 + 0,16 × 0,84) / 0,04² = 7,84 × 0,2944 / 0,0016 = **1.443 estudiantes por grupo**. Con 150 por día se completan en 1.443 / 150 = 9,6, es decir, **10 días**. Conviene inscribir durante **2 semanas completas**, y el resultado se conoce **30 días después** del último ingreso. Una respuesta completa advierte además que la prueba no debería cruzar las semanas de exámenes, porque cambian el comportamiento (ejercicio 3 a).
  - Sin la espera de 30 días para medir el resultado, el ítem tiene como máximo 3,5 puntos.
- b) No cortar (1,5), criterio fijado antes (1,5), métrica de resguardo (1).
  - Mirar el valor p antes de tiempo y cortar en cuanto baja de 0,05 infla la tasa de falsos positivos (peeking). Además, en los dos temas el resultado se mide a los 30 días, así que a los 4 o 5 días ni siquiera se observó la métrica principal. El criterio se fija antes de empezar: tamaño de muestra, duración, métrica principal, nivel de significancia y efecto mínimo; o bien se usa un diseño secuencial con corrección.
  - Métricas de resguardo: tema D, ingreso promedio por cliente o costo total de los descuentos; tema E, horas de tutor por estudiante, satisfacción de los estudiantes o tasa de aprobación de materias.

## Ejercicio 3. Adaptación (30 puntos)

### a) Tipos de deriva (9 puntos)

Por situación: tipo (1,5) y datos o concepto (1,5). En la situación 3 de los dos temas se aceptan las dos respuestas si se justifican.

| Tema | Situación | Tipo | Datos o concepto | Justificación |
| --- | --- | --- | --- | --- |
| D | 1 | Abrupta | Concepto | Desde una fecha, el mismo perfil se da de baja más: cambia la relación entre las variables y la baja |
| D | 2 | Gradual | Datos | Cambia la mezcla de clientes de a poco, pero para un mismo perfil la baja no cambia |
| D | 3 | Recurrente | Concepto | Se repite cada año en la misma época, y es el mismo perfil el que se va más. Se acepta datos si se argumenta que en verano también cambia el uso |
| E | 1 | Abrupta | Datos | Cambia cómo se mide la variable desde una fecha; la relación entre la actividad real y el abandono es la misma |
| E | 2 | Gradual | Concepto | Para la misma inactividad, el abandono baja de a poco: cambia la relación |
| E | 3 | Recurrente | Concepto | Para la misma inactividad se abandona menos, y vuelve cada año. Se acepta mencionar que también cambia la distribución de la inactividad (datos) |

En el tema E, situación 1, una respuesta completa nota que la deriva de datos igual rompe el modelo, porque los valores nuevos no significan lo mismo que los que vio al entrenar, y que hay que recalcular la variable o reentrenar.

### b) Cota de Hoeffding (6 puntos)

Cálculo de ε (2), decisión (1), mínimo de ejemplos (3).

- **Tema D.** ε = √(ln(10⁶) / (2 × 3.000)) = √(13,816 / 6.000) = **0,048**. Como ΔG = 0,04 < 0,048, **la hoja no se divide**. Para dividirse hace falta ε < 0,04: n > ln(10⁶) / (2 × 0,04²) = 13,816 / 0,0032 = 4.317,3, es decir, **4.318 ejemplos**.
- **Tema E.** ε = √(ln(10⁷) / (2 × 2.500)) = √(16,118 / 5.000) = **0,057**. Como ΔG = 0,06 > 0,057, **la hoja se divide**. El mínimo es n > ln(10⁷) / (2 × 0,06²) = 16,118 / 0,0072 = 2.238,6, es decir, **2.239 ejemplos**.

### c) Elección del detector (5 puntos)

Elección justificada (2), efecto del parámetro (1,5), qué vigilar sin etiquetas (1,5).

- **Tema D.** ADWIN o DDM sobre el error son las respuestas esperadas. DDM está pensado para la tasa de error de un clasificador; ADWIN ajusta solo el tamaño de la ventana y detecta cambios abruptos y graduales. Page-Hinkley se acepta si se justifica para detectar una suba sostenida de la media del error. Bajar δ de ADWIN exige más evidencia para declarar un cambio: menos falsas alarmas, pero detección más tardía.
- **Tema E.** Page-Hinkley o ADWIN son las respuestas esperadas: Page-Hinkley detecta cambios en la media de una variable continua, como los ingresos diarios; ADWIN también sirve sobre una serie numérica. DDM no corresponde, porque está pensado para una tasa de error binaria; una respuesta que elige DDM tiene como máximo 0,5 en la elección. Bajar λ hace al detector más sensible: alarmas antes, pero más falsas alarmas.
- **Sin etiquetas (los dos temas).** Deriva de las variables de entrada (por ejemplo, PSI mayor que 0,2), cambios en la distribución de los puntajes y en la proporción de casos que caen en cada franja de decisión, y métricas intermedias que llegan antes (tema D: reclamos o pedidos de portabilidad; tema E: entregas vencidas o notas de los primeros parciales).

### d) Ciclo MAPE-K (6 puntos)

1 punto por etapa y 2 por la base de conocimiento.

| Etapa | Tema D | Tema E |
| --- | --- | --- |
| Monitorear | Calcular el error a medida que llegan las bajas reales, la deriva de las entradas y la distribución de los puntajes | Calcular los ingresos diarios, la deriva de las entradas y, al cierre del cuatrimestre, el error real |
| Analizar | El detector decide si hay un cambio y si es persistente, descartando efectos estacionales conocidos (enero y febrero) | El detector decide si hay un cambio y si es persistente, descartando las semanas de exámenes conocidas |
| Planificar | Elegir la acción: recalibrar, reentrenar con la ventana reciente o buscar hiperparámetros con Optuna dentro de un presupuesto | Lo mismo; si el cambio es de medición (situación 1), corregir el cálculo de la variable antes de reentrenar |
| Ejecutar | Entrenar el candidato, validarlo con el criterio de e), publicarlo en el registro y desplegarlo en sombra o canary | Lo mismo, con el despliegue al empezar una semana para no cambiar el modelo a mitad de un ciclo de contactos |

Base de conocimiento: versiones de modelos y sus métricas, umbrales y criterios de publicación, historial de cambios detectados y de acciones tomadas, ventanas de datos usadas para entrenar, calendario de efectos estacionales conocidos y el modelo de respaldo al que se vuelve.

### e) Criterio de publicación y controles (4 puntos)

Criterio (2) y dos controles (1 cada uno).

- Criterio de ejemplo: el modelo nuevo se publica solo si, en un conjunto reciente que no usó para entrenar, mejora la PR-AUC del vigente en al menos 0,02 y no empeora la diferencia de tasas de verdaderos positivos entre los grupos del ejercicio 2. Tiene que tener un número, un conjunto de evaluación definido y una comparación con el modelo vigente.
- Controles válidos: despliegue en sombra o canary antes de reemplazar; retroceso automático a la versión anterior si una métrica cae; un tope de reentrenamientos por período; aprobación humana para cambios grandes; un límite a cuánto puede moverse el umbral; mantener un grupo de control al azar para medir el efecto real de la intervención (bucle de retroalimentación: en los dos temas, actuar cambia el resultado que después se usa para entrenar).

## Recuperatorio, tema F (auditoría de reintegros)

Cada ítem tiene el mismo puntaje y la misma distribución que en los temas D y E. Aquí solo se indica lo que cambia. Diferencias de fondo con los temas D y E: ser marcado **perjudica** al afiliado, porque demora su reintegro, así que en equidad importa la tasa de falsos positivos; y las etiquetas existen solo para los pedidos auditados.

### Ejercicio 1

- a) Auditar: (1 − p) × 10.000. Pagar sin auditar: p × 30.000. Conviene auditar cuando p > 10.000 / (10.000 + 30.000) = **0,250**.
- b)

| p | Auditar | Pagar sin auditar | Decisión |
| --- | --- | --- | --- |
| 0,12 | 8.800 | 3.600 | Pagar |
| 0,30 | 7.000 | 9.000 | Auditar |
| 0,65 | 3.500 | 19.500 | Auditar |

- c) Con la política propuesta se revisan 3.500 + 2.500 = **6.000 casos por mes**, que son 6.000 / 30 = **200 horas**. La capacidad es 2 × 60 = 120 horas, es decir, 3.600 casos. Los pedidos con 0,10 ≤ p < 0,25 están por debajo del umbral, así que pagarlos sin auditar es la decisión de menor costo esperado. Se revisa la franja 0,25 ≤ p < 0,60: 2.500 casos y unas 83 horas. Las 37 horas que sobran (unos 1.100 casos) se usan para auditar una muestra al azar de los pedidos pagados sin auditar, que además da etiquetas sin sesgo para el ejercicio 3 c). Riesgo y control: los mismos de los temas D y E.
- d) 0,5 + 0,3 × (1 + 0,95 × 2,0 − 0,5) = 0,5 + 0,3 × 2,4 = **1,220**. α es la tasa de aprendizaje: cuánto se mueve la estimación con cada experiencia nueva. Un α alto se adapta rápido a cambios en la cola, pero el valor oscila más con el ruido.
- e) Log-odds: −1,9 + 0,8 + 0,5 + 0,3 − 0,6 = **−0,900**. Probabilidad: 1 / (1 + e^0,9) = **0,289**. Como 0,289 > 0,250, según el umbral **conviene auditar**. Con la franja 0,25–0,60, el caso **va a revisión de un analista**. Equidad: `plan_basico` funciona como sustituto del nivel socioeconómico. Como la auditoría demora el reintegro, usarla hace que los afiliados de menores ingresos esperen más su dinero; hay que verificar si aporta información legítima y medir los falsos positivos por plan, como en el ejercicio 2.
- f) Los mismos datos que en los temas D y E. Ante el reclamo de un afiliado, la explicación guardada y la versión del modelo permiten decirle por qué se auditó su pedido y verificar que la decisión fue correcta con las reglas vigentes ese día.

### Ejercicio 2

- Parte A:

| VP | FP | FN | VN | Precisión | Exhaustividad | F1 | Exactitud | Modelo trivial |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 200 | 150 | 50 | 2.100 | 200 / 350 = **0,571** | 200 / 250 = **0,800** | 400 / 600 = **0,667** | 2.300 / 2.500 = **0,920** | 2.250 / 2.500 = **0,900** |

- En c), la métrica para comparar es la PR-AUC, con el mismo argumento que en los temas D y E.

- Parte B, a):

| Grupo | Tasa de selección | Tasa de verdaderos positivos | Tasa de falsos positivos |
| --- | --- | --- | --- |
| Plan básico | 200 / 1.000 = 0,200 | 80 / 100 = 0,800 | 120 / 900 = 0,133 |
| Plan superior | 150 / 1.500 = 0,100 | 120 / 150 = 0,800 | 30 / 1.350 = 0,022 |

- Parte B, b): no hay paridad demográfica (0,200 frente a 0,100), aunque las tasas base son iguales (0,100 en los dos grupos). La igualdad de oportunidades se cumple exactamente (0,800 en los dos). Pero aquí ser marcado es un perjuicio, así que el criterio adecuado es la igualdad de la tasa de falsos positivos, o la igualdad de probabilidades (equalized odds), que exige igualar las dos tasas. Un afiliado del plan básico con un pedido correcto tiene seis veces más chance de que se lo demoren (0,133 frente a 0,022). Una respuesta que se queda en "la igualdad de oportunidades se cumple, entonces es justo" tiene como máximo 3 puntos. Medidas válidas: quitar o revisar `plan_basico` y sus sustitutos, umbrales por grupo para igualar la tasa de falsos positivos, plazo máximo de auditoría con pago provisorio, o revisión humana prioritaria para los pedidos del plan básico.

- Parte C:
  - a) n = 7,84 × (0,06 × 0,94 + 0,045 × 0,955) / 0,015² = 7,84 × 0,099375 / 0,000225 = **3.463 pedidos por grupo**. Con 300 por día se completan en 3.463 / 300 = 11,5, es decir, **12 días**. Conviene inscribir durante **2 semanas completas**, y el resultado se conoce **60 días después** del último pago: unos 74 días en total. Sin la espera de 60 días, el ítem tiene como máximo 3,5 puntos.
  - b) No cortar: a los 6 días todavía no terminó ninguna auditoría posterior, así que la "medición preliminar" no mide la métrica principal, y además mirar el valor p antes de tiempo infla los falsos positivos. El criterio se fija antes, como en los temas D y E. Métricas de resguardo: tiempo promedio hasta el pago del reintegro, proporción de pedidos correctos demorados o reclamos de afiliados.

### Ejercicio 3

- a)

| Situación | Tipo | Datos o concepto | Justificación |
| --- | --- | --- | --- |
| 1 | Gradual | Datos | Los montos cambian de a poco, pero la relación entre el monto relativo y lo indebido no cambia. Una respuesta completa nota que las variables en pesos sin ajustar sí se rompen, y que usar montos relativos o deflactados lo evita |
| 2 | Abrupta | Concepto | Desde una fecha, el mismo perfil pasa a ser indebido más seguido: cambia la relación entre las variables y la etiqueta |
| 3 | Recurrente | Datos | Cambia la mezcla de tipos de pedido cada año en la misma época, pero para un mismo tipo la proporción de indebidos es la misma |

- b) ε = √(ln(10⁵) / (2 × 2.000)) = √(11,513 / 4.000) = **0,054**. Como ΔG = 0,05 < 0,054, **la hoja no se divide**. El mínimo es n > 11,513 / (2 × 0,05²) = 11,513 / 0,005 = 2.302,6, es decir, **2.303 ejemplos**.
- c) DDM o ADWIN son las respuestas esperadas: la señal es una proporción binaria (indebido o no), que es para lo que está pensado DDM. Page-Hinkley se acepta si se justifica. Subir el nivel de alarma de 3 a 4 desvíos exige más evidencia: menos falsas alarmas, pero detección más tardía. Problema de las etiquetas: solo se conocen las de los pedidos que el modelo mandó a auditar, así que la muestra está sesgada (sesgo de selección), no se ven los indebidos que se pagaron sin auditar y, si se reentrena solo con esos datos, el modelo refuerza sus propios puntos ciegos. Solución: auditar cada mes una muestra al azar de los pedidos pagados sin auditar (por ejemplo, con la capacidad que sobra en 1 c) y usarla para medir y para reentrenar, con pesos según la probabilidad de haber sido auditado.
- d) Las cuatro etapas, con estas particularidades: monitorear incluye la muestra aleatoria de c); analizar descarta la estacionalidad conocida de marzo y abril; planificar, ante la situación 1, ajusta las variables de monto antes de reentrenar; ejecutar despliega en sombra, comparando las alertas del candidato con las del vigente. La base de conocimiento guarda lo mismo que en los temas D y E, más el calendario de estacionalidad y la lista de prestadores bajo investigación.
- e) Criterio de ejemplo: el modelo nuevo se publica solo si, sobre la muestra aleatoria auditada más reciente, mejora la PR-AUC del vigente en al menos 0,02 y no aumenta la diferencia de tasas de falsos positivos entre planes. Controles: los mismos de los temas D y E.

