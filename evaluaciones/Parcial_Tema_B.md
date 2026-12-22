# Desarrollo de sistemas de IA: parcial, tema B

**Caso: otorgamiento de microcréditos a emprendedores**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El parcial es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ejercicios 1 y 4 no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 20 minutos; ejercicio 2, 35 minutos; ejercicio 3, 30 minutos; ejercicio 4, 25 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una fintech ofrece microcréditos de $300.000 a $3.000.000 a emprendedores, muchos de ellos sin historial bancario. La solicitud se hace desde una aplicación: la persona carga sus datos, los de su emprendimiento, sus ingresos declarados y autoriza la consulta a una central de deudores. Hoy un comité de 5 analistas decide cada solicitud en un plazo de 3 a 7 días y la empresa recibe unas 9.000 solicitudes por mes.

La tasa histórica de incumplimiento es del 16 %. La empresa quiere un sistema de IA que decida en el momento de la solicitud si se otorga el crédito, si se rechaza o si pasa a un analista. Un crédito otorgado que no se paga cuesta en promedio el 70 % del capital prestado; un buen cliente rechazado representa una pérdida de ganancia de alrededor del 25 % del capital.

## Ejercicio 1. Diseño del sistema (20 puntos)

a) Formulá el objetivo del sistema en una o dos oraciones: qué decide, sobre qué casos y para quién. (3 puntos)

b) Proponé **dos métricas de negocio** y **dos métricas técnicas**. Para cada una, indicá cómo se calcula y por qué es relevante en este caso. (6 puntos)

c) Definí **dos requisitos no funcionales** medibles (por ejemplo de latencia, costo, privacidad o explicabilidad) y justificá el valor que elegís. (4 puntos)

d) Señalá **un riesgo de sesgo** concreto que podría introducir el sistema y proponé **cómo mitigarlo**. Indicá qué marco normativo de protección de datos personales aplica en Argentina y una obligación que impone a este sistema. (7 puntos)

## Ejercicio 2. Conocimiento y razonamiento (30 puntos)

### Parte A. Encadenamiento hacia atrás (15 puntos)

Un sistema experto de reglas de producción tiene esta base de conocimiento:

| Regla | Condición | Conclusión |
| --- | --- | --- |
| R1 | `ingresos_verificables` Y `cuota_menor_30pct` | `capacidad_de_pago` |
| R2 | `sin_atrasos_12m` | `buen_historial` |
| R3 | `referencia_comunitaria` Y `emprendimiento_mas_1_anio` | `buen_historial` |
| R4 | `capacidad_de_pago` Y `buen_historial` | `aprobar_credito` |
| R5 | `deuda_en_mora` | `rechazar_credito` |

Para una solicitud, la memoria de trabajo contiene estos hechos: `ingresos_verificables`, `cuota_menor_30pct`, `referencia_comunitaria` y `emprendimiento_mas_1_anio`. No hay información sobre `sin_atrasos_12m` ni sobre `deuda_en_mora`.

a) Aplicá encadenamiento hacia atrás con la meta `aprobar_credito`. Dibujá el árbol de submetas e indicá, en orden, qué regla se intenta para cada submeta y si se cumple. Probá las reglas en orden de número. (8 puntos)

b) Indicá si se alcanza la meta. Explicá qué hecho le preguntaría el sistema al usuario si funcionara de forma interactiva y en qué momento lo haría. (3 puntos)

c) La regla R5 nunca se evalúa en este razonamiento. Explicá por qué y qué problema de diseño muestra para este caso. Proponé un cambio en la base de conocimiento o en la estrategia de control que lo resuelva. (4 puntos)

### Parte B. Red bayesiana (10 puntos)

La siguiente red bayesiana modela el incumplimiento de un crédito:

```
Caída de ventas (C)  -->  Incumplimiento (I)  -->  Atraso en la primera cuota (A)
```

| Probabilidad | Valor |
| --- | --- |
| P(C = sí) | 0,20 |
| P(I = sí \| C = sí) | 0,40 |
| P(I = sí \| C = no) | 0,10 |
| P(A = sí \| I = sí) | 0,80 |
| P(A = sí \| I = no) | 0,15 |

a) Calculá P(I = sí | A = sí). Mostrá el cálculo de P(I = sí). (4 puntos)

b) Calculá P(I = sí | A = sí, C = sí). Indicá qué supuesto de independencia de la red usás para resolverlo. (6 puntos)

### Parte C. Arquitectura híbrida (5 puntos)

La fintech quiere que un asistente le explique a cada persona rechazada, en lenguaje simple, por qué no se le otorgó el crédito. Usa un LLM con recuperación (RAG) sobre la política de crédito y un grafo con las solicitudes y sus referencias:

```
(:Solicitante {cuit, en_mora})-[:REFERENCIA_DE]->(:Solicitante)
(:Solicitante)-[:PIDIO]->(:Solicitud {id, estado})
```

a) Escribí una consulta en Cypher (o en SPARQL, con un esquema equivalente) que devuelva las solicitudes pendientes de personas cuya referencia comunitaria está en mora. (2 puntos)

b) Indicá dónde ubicarías un guardrail basado en reglas en el flujo del asistente y escribí dos reglas concretas que debería aplicar. Explicá por qué no alcanza con pedírselo al LLM en el prompt. (3 puntos)

## Ejercicio 3. Aprendizaje automático aplicado (25 puntos)

Un integrante del equipo escribió este pipeline de entrenamiento:

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("solicitudes.csv")
X = df.drop(columns=["incumplio"])
y = df["incumplio"]
num_cols = ["monto", "ingreso_mensual", "cuota_sobre_ingreso", "edad"]

esc = StandardScaler()
X[num_cols] = esc.fit_transform(X[num_cols])

X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

modelo = LogisticRegression(max_iter=1000)
print(cross_val_score(modelo, X_tr, y_tr, cv=5, scoring="roc_auc").mean())
```

a) Identificá la **fuga de datos** del pipeline. Explicá por qué es una fuga y qué efecto tiene sobre la métrica informada. (6 puntos)

b) Reescribí el código para corregirla. Usá `Pipeline` de scikit-learn y explicá por qué tu versión evita la fuga también dentro de la validación cruzada. Indicá además qué tipo de partición usarías si las solicitudes tienen fecha y el modelo se va a usar sobre solicitudes futuras. (8 puntos)

c) Con el pipeline corregido se compararon dos modelos con validación cruzada estratificada de 5 particiones. Los resultados son:

| Modelo | ROC-AUC en entrenamiento | ROC-AUC en validación (media ± desvío) | PR-AUC en validación (media ± desvío) | Explicación de cada decisión |
| --- | --- | --- | --- | --- |
| Regresión logística | 0,76 | 0,74 ± 0,01 | 0,39 ± 0,02 | Coeficientes por variable |
| Random forest | 0,99 | 0,77 ± 0,05 | 0,44 ± 0,07 | Requiere SHAP |

Elegí uno de los dos modelos para continuar y justificá tu elección. En la justificación, explicá qué te dicen la diferencia entre entrenamiento y validación y el desvío de cada modelo, y qué peso tiene la explicabilidad cuando el sistema rechaza un crédito. (11 puntos)

## Ejercicio 4. Puesta en producción (25 puntos)

El modelo tiene que responder **en el momento de la solicitud**, mientras la persona espera en la aplicación.

a) Elegí un patrón de despliegue y justificá la elección con los datos del caso. Indicá qué partes del cálculo podrías dejar en un proceso por lotes (por ejemplo, variables precalculadas) y qué ganarías con eso. (6 puntos)

b) Definí el contrato de la API: campos de entrada con su tipo y validación, campos de salida y respuestas ante errores. Podés escribirlo como JSON de ejemplo o como modelos de Pydantic. (7 puntos)

c) Indicá qué vas a monitorear en producción. Incluí al menos una métrica del servicio, una de calidad de datos, una de deriva y una de negocio, con el umbral que dispararía una alerta. (6 puntos)

d) Indicá cuándo reentrenarías el modelo y cómo pondrías en producción una versión nueva sin arriesgar la cartera (por ejemplo, despliegue en sombra o canary). Tené en cuenta que el incumplimiento se conoce recién meses después de otorgar el crédito y que solo se observa en los créditos aprobados. (6 puntos)
