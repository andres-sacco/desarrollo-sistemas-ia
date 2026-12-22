# Desarrollo de sistemas de IA: clave de corrección de los parciales

Documento para el equipo docente. No se entrega a los estudiantes.

## Criterios generales

- Se corrigen la precisión conceptual, la justificación de las decisiones de diseño y la corrección de los cálculos.
- En los ejercicios 1 y 4 se valora más el fundamento que la respuesta: una decisión distinta de la sugerida, bien justificada con los datos del caso, recibe el puntaje completo.
- En los cálculos, un error aritmético con el planteo correcto pierde como máximo la mitad del puntaje del ítem. Un resultado sin desarrollo recibe como máximo la mitad.
- Un error arrastrado de un ítem anterior no se penaliza de nuevo si el planteo del ítem siguiente es correcto.
- Se aprueba con 60 de 100 puntos. Equivalencia sugerida a la escala de 1 a 10: 60 = 4; 70 = 5; 76 = 6; 82 = 7; 88 = 8; 94 = 9; 100 = 10.

## Ejercicio 1. Diseño del sistema (20 puntos, los tres temas)

| Ítem | Puntos | Respuesta completa | Errores frecuentes |
| --- | --- | --- | --- |
| a) Objetivo | 3 | Dice qué decide el sistema, sobre qué casos, para quién y con qué fin de negocio. Deja claro si el sistema decide solo o asiste a una persona | Describir la técnica ("un modelo de clasificación") en lugar del objetivo |
| b) Métricas | 6 | Dos de negocio y dos técnicas, cada una con su cálculo y su relevancia (0,75 punto por métrica bien definida y 0,75 por la justificación) | Usar exactitud (accuracy) con clases desbalanceadas sin advertirlo; confundir métricas de negocio con técnicas |
| c) Requisitos no funcionales | 4 | Dos requisitos con un valor medible y la razón del valor | Requisitos sin número ("que sea rápido") o funcionales |
| d) Sesgo, mitigación y norma | 7 | Riesgo concreto y causal (2), mitigación verificable (2), Ley 25.326 de Protección de los Datos Personales (1) y una obligación aplicable (2) | Mitigación genérica ("usar datos sin sesgo"); citar solo el AI Act europeo |

Ejemplos aceptables por tema:

- **Tema A (fraude).** Negocio: monto de fraude evitado por mes; costo de investigación por fraude detectado; proporción de reclamos legítimos demorados. Técnicas: PR-AUC; exhaustividad (recall) con una precisión mínima del 30 %; precisión en el 5 % de reclamos con mayor puntaje. Requisitos: puntaje disponible antes del pago automático, a los 5 días hábiles, o en menos de 500 ms si se elige tiempo real; explicación de las tres variables que más pesan en cada alerta, para que el analista sepa qué investigar. Sesgo: marcar más reclamos de ciertas zonas o de talleres de barrios populares porque históricamente se investigaron más (sesgo de selección en las etiquetas). Mitigación: comparar tasas de alerta y precisión por zona, investigar una muestra aleatoria para tener etiquetas sin sesgo y quitar variables que funcionen como sustituto de la zona. Obligación de la Ley 25.326: finalidad (usar los datos solo para la gestión del siniestro), seguridad y confidencialidad de los datos, o derecho de acceso y rectificación del asegurado.
- **Tema B (microcréditos).** Negocio: tasa de incumplimiento de la cartera; volumen de crédito otorgado; proporción de solicitudes resueltas sin analista. Técnicas: ROC-AUC; puntaje de Brier o curva de calibración; exhaustividad sobre los incumplidores. Requisitos: respuesta en menos de 2 segundos (p95), porque la persona espera en la aplicación; motivo de rechazo comunicable en lenguaje simple. Sesgo: penalizar a mujeres, jóvenes o personas de barrios populares por falta de historial bancario, o por variables sustitutas como el código postal. Mitigación: medir la tasa de aprobación y la igualdad de oportunidades por grupo, evaluar el impacto con y sin variables sustitutas y definir revisión humana para los rechazos cercanos al umbral. Obligación: consentimiento informado para consultar la central de deudores; el titular tiene derecho a conocer y rectificar los datos usados para decidir.
- **Tema C (turnos).** Negocio: turnos recuperados por mes; costo de llamadas por turno recuperado; quejas por sobreturno. Técnicas: ROC-AUC; puntaje de Brier; precisión entre los pacientes que se llaman. Requisitos: el proceso termina antes de las 8 de la mañana del día anterior al turno; los datos de salud no salen de la infraestructura de la red, cifrados en reposo. Sesgo: los pacientes de zonas alejadas o con trabajos informales faltan más por causas estructurales; el sobreturno puede darles peor atención, y una política mal diseñada puede terminar asignándoles menos turnos. Mitigación: usar la predicción solo para ofrecer más apoyo (llamada, transporte, cambio de horario) y nunca para negar turnos; auditar el desempeño por zona. Obligación: los datos de salud son datos sensibles en la Ley 25.326, y su tratamiento exige resguardos especiales y secreto profesional.

## Ejercicio 2, parte A. Reglas (15 puntos)

### Tema A: encadenamiento hacia adelante

| Ciclo | Conjunto conflicto | Se dispara | Hecho nuevo |
| --- | --- | --- | --- |
| 1 | R1, R2 | R1 | `patron_temporal_sospechoso` |
| 2 | R2 | R2 | `riesgo_documental` |
| 3 | R3 | R3 | `derivar_a_investigador` |
| 4 | R5 | R5 | `suspender_pago_automatico` |
| 5 | vacío | ninguna | fin |

- a) 8 puntos: 2 por cada ciclo correcto (conjunto conflicto, regla y hecho). Se acepta incluir en el conjunto conflicto las reglas ya disparadas, siempre que se indique que no se repiten.
- b) 3 puntos: la memoria final tiene los 4 hechos iniciales más los 4 derivados (1,5). R4 no se dispara porque falta `monto_alto` (1,5).
- c) 4 puntos: la explicación recorre la traza hacia atrás. Ejemplo: "Se suspendió el pago (R5) porque el caso se derivó a un investigador. Se derivó (R3) porque hay un patrón temporal sospechoso y un riesgo documental. El patrón temporal (R1) surge de que la póliza es nueva y la denuncia fue tardía. El riesgo documental (R2) surge de que el taller está observado y no hay denuncia policial." Pierde puntos si solo nombra la última regla.

### Tema B: encadenamiento hacia atrás

Árbol de submetas, en el orden de exploración:

1. Meta `aprobar_credito`: solo R4 la concluye. Submetas: `capacidad_de_pago` y `buen_historial`.
2. `capacidad_de_pago`: R1. Submetas `ingresos_verificables` (hecho, se cumple) y `cuota_menor_30pct` (hecho, se cumple). Se cumple.
3. `buen_historial`: se prueba R2. Submeta `sin_atrasos_12m`: no es un hecho y ninguna regla la concluye, así que falla (o se pregunta al usuario). Se prueba R3: `referencia_comunitaria` y `emprendimiento_mas_1_anio` son hechos. Se cumple.
4. R4 se cumple: se alcanza `aprobar_credito`.

- a) 8 puntos: árbol correcto (3), orden de las reglas probado (3), retroceso de R2 a R3 (2).
- b) 3 puntos: sí se alcanza la meta. En modo interactivo, el sistema preguntaría por `sin_atrasos_12m` al intentar R2, porque es un hecho primitivo que ninguna regla deriva. Si el usuario responde que sí, R3 ya no se prueba.
- c) 4 puntos: R5 no se evalúa porque no concluye la meta ni ninguna submeta; el encadenamiento hacia atrás solo explora las reglas relevantes para la meta (2). El problema es que el sistema podría aprobar un crédito a alguien con deuda en mora, porque nadie la verificó (1). Soluciones válidas: agregar `no deuda_en_mora` como condición de R4; evaluar primero la meta `rechazar_credito`; o usar las reglas de exclusión como un filtro previo con encadenamiento hacia adelante (1).

### Tema C: encadenamiento hacia adelante con refracción por conclusión

| Ciclo | Conjunto conflicto | Se dispara | Hecho nuevo |
| --- | --- | --- | --- |
| 1 | R1, R2 | R1 | `riesgo_ausencia_alto` |
| 2 | R3, R4 (R2 ya no se activa porque su conclusión está en la memoria) | R3 | `sobreturno_permitido` |
| 3 | R4 | R4 | `llamar_para_confirmar` |
| 4 | vacío | ninguna | fin |

- a) 8 puntos: 2 por cada ciclo y 2 por excluir R2 del ciclo 2 con la razón correcta.
- b) 3 puntos: la memoria final tiene los 4 hechos iniciales más los 3 derivados. R2 no se dispara porque su conclusión ya estaba; R5 no, porque falta `paciente_internado`.
- c) 4 puntos: hacia atrás con la meta `sobreturno_permitido` se evalúa R3, que pide `riesgo_ausencia_alto` (R1, que se cumple; si fallara, R2) y `especialidad_con_lista_espera` (hecho). R4 y R5 no se evalúan. Para procesar todos los turnos y obtener todas las acciones (llamar, sobreturno, cancelar), conviene encadenar hacia adelante, guiado por los datos. Hacia atrás conviene cuando hay una meta puntual que verificar.

## Ejercicio 2, parte B. Red bayesiana (10 puntos)

### Tema A

- a) P(T) = P(T|F)P(F) + P(T|¬F)P(¬F) = 0,60 × 0,05 + 0,10 × 0,95 = 0,030 + 0,095 = 0,125. P(F|T) = 0,030 / 0,125 = **0,240**. (4 puntos: 2 por P(T) y 2 por la posterior)
- b) Como T y D son condicionalmente independientes dado F (ambas dependen solo de F), P(T, D | F) = P(T|F) P(D|F). (2 puntos)
  - Numerador: 0,05 × 0,60 × 0,70 = 0,021.
  - Para F = no: 0,95 × 0,10 × 0,20 = 0,019.
  - P(F | T, D) = 0,021 / (0,021 + 0,019) = **0,525**. (4 puntos)
  - Comentario que suma: con un costo de investigación de $80.000 y un fraude de $1.500.000, conviene investigar cuando la probabilidad supera 80.000 / 1.500.000 ≈ 0,053, así que ya con T = sí (0,24) se justifica investigar.

### Tema B

- a) P(I) = 0,40 × 0,20 + 0,10 × 0,80 = 0,08 + 0,08 = 0,160. P(A) = 0,80 × 0,16 + 0,15 × 0,84 = 0,128 + 0,126 = 0,254. P(I|A) = 0,128 / 0,254 = **0,504**. (4 puntos: 1 por P(I), 1 por P(A) y 2 por la posterior)
- b) En la cadena C → I → A, A es independiente de C dado I, por eso P(A | I, C) = P(A | I). (2 puntos)
  - P(I | A, C) = P(A|I) P(I|C) / [P(A|I) P(I|C) + P(A|¬I) P(¬I|C)] = 0,80 × 0,40 / (0,32 + 0,15 × 0,60) = 0,32 / 0,41 = **0,780**. (4 puntos)
  - Comentario que suma: con las pérdidas del caso, rechazar conviene cuando 0,70 p > 0,25 (1 − p), es decir p > 0,263.

### Tema C

- a) P(A) = Σ P(A|L,R) P(L) P(R), con L y R independientes. (4 puntos)
  - L = sí, R = sí: 0,50 × 0,30 × 0,40 = 0,060
  - L = sí, R = no: 0,20 × 0,30 × 0,60 = 0,036
  - L = no, R = sí: 0,25 × 0,70 × 0,40 = 0,070
  - L = no, R = no: 0,05 × 0,70 × 0,60 = 0,021
  - P(A) = **0,187**
- b) P(L | A) = (0,060 + 0,036) / 0,187 = 0,096 / 0,187 = **0,513**. (4 puntos) L y R no tienen padres comunes ni camino activo entre ellas, por eso son independientes a priori. A es un colisionador (estructura en V): al observarlo se activa el camino L → A ← R y aparece la dependencia, el efecto de "explicación alternativa". Si sabemos que el paciente faltó y además que no confirmó, la probabilidad de que el turno fuera lejano baja. (2 puntos)

## Ejercicio 2, parte C. Arquitectura híbrida (5 puntos)

**a) Consulta (2 puntos).** 1 punto por el patrón correcto (nodos, relaciones y filtro) y 1 por la agregación o el filtro final. Se aceptan errores menores de sintaxis si la lógica es correcta. Soluciones de referencia en Cypher:

```
// Tema A
MATCH (r:Reclamo {sospechoso: true})-[:REPARADO_EN]->(t:Taller)
WITH t, count(r) AS n
WHERE n > 3
RETURN t.nombre, n ORDER BY n DESC

// Tema B
MATCH (s:Solicitante)-[:PIDIO]->(sol:Solicitud {estado: "pendiente"}),
      (ref:Solicitante {en_mora: true})-[:REFERENCIA_DE]->(s)
RETURN DISTINCT sol.id, s.cuit

// Tema C
MATCH (p:Paciente)-[:TIENE]->(t:Turno {estado: "pendiente"})-[:DE_ESPECIALIDAD]->(e:Especialidad)
WHERE p.ausencias_previas >= 2 AND e.lista_espera = true
RETURN p.id, t.fecha, e.nombre
```

En el tema B se acepta la relación en el sentido inverso si se aclara cómo se lee `REFERENCIA_DE`.

**b) Guardrail (3 puntos).** Ubicación (1): a la salida del LLM, antes de mostrar la respuesta, y opcionalmente también a la entrada. Dos reglas concretas y verificables (1). Por qué no alcanza con el prompt (1): el LLM no es determinista y puede ignorar instrucciones o ser manipulado por texto de la entrada (inyección); una regla fuera del modelo se cumple siempre y se puede probar. Ejemplos de reglas:

- **Tema A.** El resumen no afirma que hay fraude ni recomienda rechazar el pago, solo describe señales; toda cláusula citada existe en las condiciones recuperadas; no incluye datos personales de terceros.
- **Tema B.** La explicación no menciona atributos protegidos (género, edad, barrio) como motivo; los motivos coinciden con los que devolvió el modelo o las reglas; incluye cómo pedir la revisión y rectificar los datos (Ley 25.326).
- **Tema C.** El asistente no diagnostica ni cambia indicaciones médicas; si la consulta menciona síntomas de alarma, deriva a guardia o a un profesional; solo responde con instructivos recuperados y, si no hay, lo dice.

## Ejercicio 3. Aprendizaje automático aplicado (25 puntos)

| Ítem | Tema A | Tema B | Tema C |
| --- | --- | --- | --- |
| a) Fuga (6) | La mediana del imputador se calcula con todo el conjunto, incluido el de prueba, antes de partir | El escalador calcula media y desvío con todo el conjunto, incluido el de prueba, antes de partir; además, dentro de `cross_val_score` las particiones de validación ya fueron escaladas con estadísticas que las incluyen | La selección de variables usa la etiqueta de todo el conjunto, incluido el de prueba |
| Efecto | Información de prueba influye en el entrenamiento; la métrica es optimista, aunque en la imputación con mediana el efecto suele ser chico | Métrica optimista; efecto chico en la práctica, pero el procedimiento es incorrecto y en otros transformadores el efecto crece | Es la fuga más grave de las tres: con 120 variables, algunas parecen predictivas por azar en todo el conjunto y la métrica de prueba puede quedar muy inflada |

Puntaje de a): identificar la línea (2), explicar por qué es fuga (2), efecto sobre la métrica (2).

**b) Corrección (8 puntos).** Código esperado (tema A; en B y C cambian el transformador y el modelo):

```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

prep = ColumnTransformer(
    [("num", SimpleImputer(strategy="median"), num_cols)],
    remainder="passthrough")
pipe = Pipeline([("prep", prep),
                 ("modelo", RandomForestClassifier(random_state=42))])
pipe.fit(X_tr, y_tr)
print(average_precision_score(y_te, pipe.predict_proba(X_te)[:, 1]))
```

- Partir antes de ajustar cualquier transformación (3).
- Usar `Pipeline` (y `ColumnTransformer` si corresponde) (3).
- Explicar que en una validación cruzada, `cross_val_score(pipe, ...)` vuelve a ajustar el pipeline completo en cada partición de entrenamiento, así que la partición de validación nunca participa del ajuste (2).
- En los tres temas, además: con datos fechados corresponde una partición temporal (entrenar con el pasado y validar con casos posteriores, por ejemplo `TimeSeriesSplit`), porque así se usará el modelo. Sin esto, el ítem tiene como máximo 6 puntos.
- En el tema B, si la versión corregida aplica `cross_val_score` sobre el pipeline, corresponde el puntaje completo.

**c) Elección del modelo (11 puntos).** Se acepta cualquiera de los dos si la justificación usa los datos de la tabla. Distribución:

- Métrica adecuada (3): con clases desbalanceadas (5 % de fraude, 16 % de incumplimiento), la exactitud es engañosa: un modelo que dice siempre "no" acierta el 95 % en el tema A. PR-AUC refleja el desempeño sobre la clase positiva. En el tema C, Brier mide el error cuadrático medio entre la probabilidad predicha y lo que ocurrió: a menor valor, mejor calibración y discriminación conjunta.
- Sobreajuste y varianza (4): el modelo de ensamble tiene una brecha grande entre entrenamiento y validación (sobreajuste) y un desvío alto, por lo que la diferencia de medias (0,06 en A, 0,03 en B) está dentro de un desvío y puede no ser significativa. La regresión logística es estable.
- Decisión justificada con otros criterios (4): latencia, interpretabilidad (en B, la obligación de explicar un rechazo pesa a favor de la logística o exige SHAP), costo de operación y un paso siguiente concreto (regularizar o ajustar los hiperparámetros del ensamble, más datos, calibrar).
- Tema C: la logística tiene mejor Brier pese a menor ROC-AUC; si la decisión depende de un umbral de costo, importa la calibración. Una respuesta completa elige la logística, o elige el gradient boosting y propone calibrarlo con `CalibratedClassifierCV` y medir Brier de nuevo.

## Ejercicio 4. Puesta en producción (25 puntos)

| Ítem | Puntos | Qué se espera |
| --- | --- | --- |
| a) Patrón | 6 | Elección justificada con el plazo de la decisión, el volumen y el costo (4); qué se pierde con la alternativa (2) |
| b) Contrato | 7 | Entrada con tipos y validaciones (rangos, obligatorios, valores permitidos) (3); salida con probabilidad o puntaje, decisión o etiqueta, versión del modelo e identificador de la predicción (2); errores: 422 por validación, 503 o valor por defecto si el modelo no está disponible, y qué hace el negocio en ese caso (2) |
| c) Monitoreo | 6 | Servicio, calidad de datos, deriva y negocio, cada una con un umbral (1,5 por categoría) |
| d) Reentrenamiento y despliegue | 6 | Disparadores (periódico o por deriva o caída de la métrica) (2); retraso de la etiqueta y cómo se mide mientras tanto (2); estrategia de despliegue sin riesgo (2) |

Orientación por tema:

- **Tema A.** Los dos patrones son defendibles. Por lotes: el pago se hace a los 5 días hábiles, así que una corrida nocturna alcanza, es más simple y más barata, y permite calcular variables de toda la cartera, como cuántos reclamos tiene un taller en la semana. En tiempo real: se puede pedir documentación adicional en el momento de la carga y cortar el fraude antes de que avance. Monitoreo: tasa de alertas por día (alerta si se aleja más de 50 % de la media), proporción de nulos en el monto, PSI de las variables principales mayor que 0,2, precisión de las alertas investigadas. En d), la etiqueta llega semanas después: mientras tanto se vigila la deriva de entradas y de la distribución de puntajes. Hay un problema de etiquetas sesgadas, porque solo se confirma el fraude de lo que se investiga: conviene investigar una muestra aleatoria. Para desplegar, conviene una versión en sombra que puntúe en paralelo sin efecto, o un canary sobre una fracción de los reclamos, comparando la tasa de alertas y la precisión.
- **Tema B.** Tiempo real, con variables lentas precalculadas por lotes (historial en la central de deudores, agregados del emprendimiento) en una tabla o un almacén de características, para cumplir la latencia. Contrato: monto (entero positivo dentro del rango del producto), plazo (valores permitidos), ingreso mensual (mayor que 0), CUIT o CUIL con dígito verificador. Salida: probabilidad, decisión (otorgar, rechazar o derivar), motivos principales y versión del modelo. En d), la etiqueta llega meses después y solo de los aprobados (sesgo de selección o "reject inference"): una respuesta completa lo menciona y propone una franja de exploración controlada o métricas intermedias como el atraso en la primera cuota. Despliegue en sombra o canary con límites de monto.
- **Tema C.** Por lotes, en una corrida nocturna sobre los turnos del día siguiente: la decisión se toma con un día de anticipación, el volumen es conocido y no hace falta una API en línea. En d), las llamadas cambian el resultado (bucle de retroalimentación): si se reentrena solo con los datos observados, el modelo aprende que los pacientes de riesgo alto "no faltan" porque se los llamó. Se espera que la respuesta proponga guardar si hubo intervención y usarla como variable, mantener un grupo de control al azar sin llamada, o evaluar con una prueba A/B.
