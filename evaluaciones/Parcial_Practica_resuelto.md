# Desarrollo de sistemas de IA: parcial de práctica resuelto

**Caso: mantenimiento preventivo de cajeros automáticos**

Este parcial tiene la misma estructura, el mismo puntaje y la misma dificultad que el parcial 1 de la semana 7. Sirve para practicar: resolvelo primero en 2 horas, sin mirar la resolución, y después compará. La resolución comentada está al final. Se publica con la clase de la semana 6, cuando termina la unidad 4.

Cada ejercicio corresponde a una unidad y a las semanas en que se dio:

| Ejercicio | Unidad | Semanas |
| --- | --- | --- |
| 1. Diseño del sistema | 1 | 1 |
| 2. Conocimiento y razonamiento | 2 | 2 a 4 (parte A: semana 2; parte B: semana 3; parte C: semana 4) |
| 3. Aprendizaje automático aplicado | 3 | 5 |
| 4. Puesta en producción | 4 | 6 |

Si un ejercicio te cuesta, repasá la presentación, el laboratorio y la guía de esa semana. Para el parcial 2 (unidades 5 a 7) se practica con los cuestionarios de práctica.

## Instrucciones

- Duración: 2 horas. Individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano.
- Justificá cada decisión de diseño. En los ejercicios 1 y 4 no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 20 minutos; ejercicio 2, 35 minutos; ejercicio 3, 30 minutos; ejercicio 4, 25 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Un banco tiene 3.000 cajeros automáticos. Cada cajero envía cada 5 minutos datos de su estado: temperatura, errores de la lectora de tarjetas, errores del dispensador, billetes disponibles y conexión. En promedio, el 4 % de los cajeros tiene una falla que lo deja fuera de servicio en las 24 horas siguientes. Hoy los técnicos solo van cuando el cajero ya está caído.

El banco quiere un sistema de IA que, cada noche, indique qué cajeros conviene visitar al día siguiente en forma preventiva. Una visita preventiva cuesta $20.000. Un cajero fuera de servicio durante un día cuesta en promedio $180.000, entre la reparación urgente, las comisiones perdidas y los reclamos.

## Ejercicio 1. Diseño del sistema (20 puntos)

a) Formulá el objetivo del sistema en una o dos oraciones: qué decide, sobre qué casos y para quién. (3 puntos)

b) Proponé **dos métricas de negocio** y **dos métricas técnicas**. Para cada una, indicá cómo se calcula y por qué es relevante en este caso. (6 puntos)

c) Definí **dos requisitos no funcionales** medibles y justificá el valor que elegís. (4 puntos)

d) Señalá **un riesgo de sesgo** concreto que podría introducir el sistema y proponé **cómo mitigarlo**. Indicá qué marco normativo de protección de datos personales aplica en Argentina y si este sistema trata datos personales. (7 puntos)

## Ejercicio 2. Conocimiento y razonamiento (30 puntos)

### Parte A. Encadenamiento hacia adelante (15 puntos)

| Regla | Condición | Conclusión |
| --- | --- | --- |
| R1 | `errores_lectora_altos` Y `temperatura_alta` | `falla_hardware_probable` |
| R2 | `billetes_bajos` | `recarga_necesaria` |
| R3 | `falla_hardware_probable` Y `zona_alta_demanda` | `visita_urgente` |
| R4 | `visita_urgente` | `avisar_sucursal` |
| R5 | `sin_conexion` | `falla_red` |

La memoria de trabajo contiene al inicio: `errores_lectora_altos`, `temperatura_alta`, `zona_alta_demanda` y `billetes_bajos`.

a) Aplicá encadenamiento hacia adelante. Para cada ciclo, indicá el conjunto conflicto, la regla que se dispara y los hechos nuevos. Resolvé los conflictos con el menor número de regla y no vuelvas a disparar una regla ya disparada. (8 puntos)

b) Indicá qué hechos contiene la memoria de trabajo al terminar y qué reglas no se dispararon, explicando por qué. (3 puntos)

c) El jefe de sucursal pregunta: "¿Por qué me avisaron?". Escribí la explicación que debería dar el sistema a partir de la traza. (4 puntos)

### Parte B. Red bayesiana (10 puntos)

```
Mantenimiento atrasado (M)  -->  Falla en 24 h (F)  -->  Alerta del sensor (S)
```

| Probabilidad | Valor |
| --- | --- |
| P(M = sí) | 0,25 |
| P(F = sí \| M = sí) | 0,30 |
| P(F = sí \| M = no) | 0,05 |
| P(S = sí \| F = sí) | 0,90 |
| P(S = sí \| F = no) | 0,10 |

a) Calculá P(F = sí | S = sí). Mostrá el cálculo de P(F = sí) y de P(S = sí). (4 puntos)

b) Calculá P(F = sí | S = sí, M = sí). Indicá qué supuesto de independencia de la red usás. (6 puntos)

### Parte C. Arquitectura híbrida (5 puntos)

Los técnicos usan un asistente que responde preguntas con un LLM y recuperación (RAG) sobre los manuales de los cajeros. El banco también tiene un grafo con el historial:

```
(:Cajero {id, zona})-[:TUVO]->(:Falla {fecha, tipo})
```

a) Escribí una consulta en Cypher que devuelva los cajeros con más de 2 fallas de tipo "lectora", ordenados de mayor a menor. (2 puntos)

b) Indicá dónde ubicarías un guardrail basado en reglas en el flujo del asistente y escribí dos reglas concretas. Explicá por qué no alcanza con pedírselo al LLM en el prompt. (3 puntos)

## Ejercicio 3. Aprendizaje automático aplicado (25 puntos)

```python
import pandas as pd
from sklearn.utils import resample
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score

df = pd.read_csv("cajeros_dia.csv")       # una fila por cajero y día; 4 % de fallas
fallas = df[df["falla_24h"] == 1]
sanos = df[df["falla_24h"] == 0]
fallas_up = resample(fallas, n_samples=len(sanos), replace=True, random_state=0)
df_bal = pd.concat([sanos, fallas_up])

X = df_bal.drop(columns=["falla_24h", "fecha"])
y = df_bal["falla_24h"]
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=0)
modelo = RandomForestClassifier(random_state=0).fit(X_tr, y_tr)
print(average_precision_score(y_te, modelo.predict_proba(X_te)[:, 1]))
```

a) Identificá la **fuga de datos**. Explicá por qué es una fuga y qué efecto tiene sobre la métrica informada. Señalá además otro problema de la evaluación, aunque no sea una fuga. (6 puntos)

b) Reescribí el código para corregirla e indicá qué partición usarías, sabiendo que el modelo se va a usar sobre días futuros. Explicá cómo evitarías la fuga también dentro de una validación cruzada. (8 puntos)

c) Con el código corregido se compararon dos modelos con validación temporal de 5 particiones:

| Modelo | PR-AUC en entrenamiento | PR-AUC en validación (media ± desvío) | ROC-AUC en validación (media ± desvío) | Tiempo para puntuar los 3.000 cajeros |
| --- | --- | --- | --- | --- |
| Regresión logística | 0,31 | 0,29 ± 0,02 | 0,84 ± 0,01 | 0,1 s |
| Gradient boosting | 0,72 | 0,38 ± 0,03 | 0,88 ± 0,01 | 0,8 s |

Elegí uno de los dos modelos y justificá tu elección con los datos de la tabla. Compará la situación con la del parcial: ¿la diferencia entre los modelos es significativa? ¿Importa la diferencia de tiempo? (11 puntos)

## Ejercicio 4. Puesta en producción (25 puntos)

a) Elegí un patrón de despliegue y justificalo con los datos del caso. Mencioná qué perderías con otra opción. (6 puntos)

b) Definí el contrato de entrada y salida del componente: campos con su tipo y validación, campos de salida y manejo de registros inválidos. (7 puntos)

c) Indicá qué vas a monitorear: al menos una métrica de la ejecución, una de calidad de datos, una de deriva y una de negocio, con el umbral que dispararía una alerta. (6 puntos)

d) Indicá cuándo reentrenarías y cómo pondrías en producción una versión nueva. Tené en cuenta que las visitas preventivas evitan fallas y, por lo tanto, cambian las etiquetas con las que se reentrena. (6 puntos)

---

## Resolución comentada

### Ejercicio 1

- **a)** "Cada noche, el sistema estima para cada cajero la probabilidad de que falle en las 24 horas siguientes y le propone al coordinador de técnicos qué cajeros visitar al día siguiente, para reducir el tiempo fuera de servicio al menor costo." Dice qué decide, sobre qué, para quién y con qué fin, y deja claro que propone y una persona organiza la ruta.
- **b)** Negocio: horas fuera de servicio por cajero y por mes (suma de las caídas dividida por los cajeros), porque es lo que el banco quiere bajar; costo total de mantenimiento (visitas preventivas más reparaciones urgentes), porque una política que visita todo baja las caídas pero cuesta demasiado. Técnicas: PR-AUC, porque las fallas son el 4 % y la exactitud engaña (decir "no falla" acierta el 96 %); exhaustividad entre los 150 cajeros de mayor puntaje (el 5 %), porque es la capacidad diaria de los técnicos.
- **c)** La corrida nocturna termina antes de las 6, para que el coordinador arme las rutas antes de que salgan los técnicos (con 3.000 cajeros y un modelo de árboles, minutos alcanzan de sobra). Cada recomendación incluye las tres señales que más pesan, para que el técnico sepa qué revisar; se mide con una auditoría de 20 recomendaciones por mes.
- **d)** Sesgo: los cajeros de zonas con menos tráfico o de barrios periféricos tienen menos datos y menos visitas históricas; el modelo puede recomendarlos menos y dejar a esas zonas más tiempo sin servicio. Mitigación: medir la exhaustividad y las horas fuera de servicio por zona, y fijar un mínimo de visitas por zona. Normativa: Ley 25.326. Los datos de telemetría de los cajeros no son datos personales; sí lo serían si se usaran datos de las transacciones de clientes, que no hacen falta para este sistema. Una respuesta que lo note y lo justifique recibe el puntaje completo.

### Ejercicio 2, parte A

| Ciclo | Conjunto conflicto | Se dispara | Hecho nuevo |
| --- | --- | --- | --- |
| 1 | R1, R2 | R1 | `falla_hardware_probable` |
| 2 | R2, R3 | R2 | `recarga_necesaria` |
| 3 | R3 | R3 | `visita_urgente` |
| 4 | R4 | R4 | `avisar_sucursal` |
| 5 | vacío | ninguna | fin |

- **b)** La memoria final tiene los 4 hechos iniciales más los 4 derivados. R5 no se dispara porque falta `sin_conexion`.
- **c)** "Se avisó a la sucursal (R4) porque el cajero necesita una visita urgente. Necesita una visita urgente (R3) porque hay una falla de hardware probable en una zona de alta demanda. La falla de hardware es probable (R1) porque la lectora tiene muchos errores y la temperatura es alta." Además, por separado, necesita recarga (R2) porque tiene pocos billetes. Pierde puntos si solo nombra la última regla o si mezcla la recarga con el motivo del aviso.

### Ejercicio 2, parte B

- **a)** P(F) = 0,30 × 0,25 + 0,05 × 0,75 = 0,075 + 0,0375 = 0,113 (0,1125). P(S) = 0,90 × 0,1125 + 0,10 × 0,8875 = 0,10125 + 0,08875 = 0,190. P(F | S) = 0,10125 / 0,19 = **0,533**.
- **b)** En la cadena M → F → S, S es independiente de M dado F, así que P(S | F, M) = P(S | F). P(F | S, M) = 0,90 × 0,30 / (0,90 × 0,30 + 0,10 × 0,70) = 0,27 / 0,34 = **0,794**.
- Comentario: con los costos del caso, conviene visitar cuando p > 20.000 / (20.000 + 180.000) = 0,100. Una alerta sola ya lleva la probabilidad a 0,533.

### Ejercicio 2, parte C

```
MATCH (c:Cajero)-[:TUVO]->(f:Falla {tipo: "lectora"})
WITH c, count(f) AS n
WHERE n > 2
RETURN c.id, n ORDER BY n DESC
```

Guardrail a la salida del LLM, antes de mostrar la respuesta al técnico. Reglas: toda indicación cita una sección del manual recuperado y la sección existe; nunca indica abrir la bóveda o manipular el efectivo sin el procedimiento de doble control; si la pregunta no está cubierta por los manuales, responde que no sabe y deriva al soporte. No alcanza con el prompt porque el LLM no es determinista y puede ignorar instrucciones; una regla fuera del modelo se cumple siempre y se puede probar.

### Ejercicio 3

- **a)** El sobremuestreo se hace antes de partir: cada falla se copia muchas veces y las copias caen en el entrenamiento y en la prueba. El bosque memoriza esas filas y las reconoce en la prueba, así que la PR-AUC queda muy inflada, cerca de 1. Otro problema: el conjunto de prueba queda con 50 % de fallas, no con el 4 % real, así que la PR-AUC tampoco es comparable con la que se verá en producción. Y la partición aleatoria mezcla días: el modelo ve el futuro.
- **b)** Partir primero, por fecha: entrenar con los días anteriores y probar con los posteriores. Balancear solo dentro del entrenamiento, o mejor, no duplicar y usar `class_weight="balanced"`:

```python
df = df.sort_values("fecha")
corte = df["fecha"].quantile(0.8)
train, test = df[df["fecha"] <= corte], df[df["fecha"] > corte]
X_tr, y_tr = train.drop(columns=["falla_24h", "fecha"]), train["falla_24h"]
X_te, y_te = test.drop(columns=["falla_24h", "fecha"]), test["falla_24h"]
modelo = RandomForestClassifier(class_weight="balanced", random_state=0).fit(X_tr, y_tr)
print(average_precision_score(y_te, modelo.predict_proba(X_te)[:, 1]))
```

En una validación cruzada se usa `TimeSeriesSplit`. Si se quiere sobremuestrear, va dentro del pipeline (por ejemplo, el `Pipeline` de imbalanced-learn), para que se aplique solo a la parte de entrenamiento de cada partición.

- **c)** Conviene el gradient boosting. Tiene más sobreajuste (0,72 contra 0,38), pero su PR-AUC de validación supera a la de la regresión logística por 0,09, unas tres veces el desvío: a diferencia de la tabla del parcial, la diferencia es clara y no está dentro del ruido. La ROC-AUC también mejora. El tiempo no importa: es una corrida nocturna por lotes y 0,8 segundos para 3.000 cajeros sobra. Pasos siguientes: regularizar el boosting (menos profundidad, más regularización) para achicar la brecha, calibrar las probabilidades antes de aplicar el umbral de 0,100 y mirar las explicaciones SHAP para el técnico.

### Ejercicio 4

- **a)** Lote nocturno: la decisión es qué visitar al día siguiente, el volumen es fijo (3.000 cajeros) y no hace falta una API en línea. Con streaming sobre la telemetría se podrían detectar fallas inminentes durante el día, pero cuesta más y los técnicos igual salen con una ruta planificada. Una respuesta que combine lote para la ruta y una regla en streaming para alarmas críticas también es completa.
- **b)** Entrada por cajero: `id` (texto, existe en el maestro de cajeros), `fecha` (fecha válida, la del día), `temperatura_media` (real entre −10 y 80), `errores_lectora` y `errores_dispensador` (enteros ≥ 0), `billetes_disponibles` (entero ≥ 0), `horas_sin_conexion` (real entre 0 y 24). Salida: `id`, `probabilidad`, `visitar` (sí o no según el umbral), las tres señales principales, la versión del modelo y el identificador de la corrida. Registros inválidos: se apartan en una tabla de rechazos con el motivo, no frenan la corrida y, si superan el 5 %, se alerta antes de publicar la lista.
- **c)** Ejecución: la corrida termina antes de las 6 (alerta si no terminó a las 5:30). Calidad: proporción de cajeros sin datos de las últimas 24 horas (alerta si supera el 3 %). Deriva: PSI de los errores de la lectora contra el entrenamiento (alerta si supera 0,25). Negocio: horas fuera de servicio por cajero en la semana (alerta si sube 20 % frente a la media de las últimas 4 semanas).
- **d)** Reentrenar cada mes y también si la deriva o la PR-AUC de las últimas semanas cruza su umbral. El problema central es el bucle de retroalimentación: si se visita un cajero y no falla, no se sabe si no iba a fallar o si la visita lo evitó. Hay que registrar si hubo visita y usarla como variable, y dejar un pequeño grupo al azar de cajeros recomendados sin visita preventiva, o evaluar con una prueba A/B por zonas. Para desplegar, correr el modelo nuevo en sombra durante 2 semanas, comparar su lista con la del actual y con las fallas reales, y publicarlo si supera al actual en la PR-AUC fijada de antemano.
