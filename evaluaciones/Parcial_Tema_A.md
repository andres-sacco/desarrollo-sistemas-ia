# Desarrollo de sistemas de IA: parcial, tema A

**Caso: detección de fraude en reclamos de seguros de autos**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El parcial es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ejercicios 1 y 4 no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 20 minutos; ejercicio 2, 35 minutos; ejercicio 3, 30 minutos; ejercicio 4, 25 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una aseguradora de autos recibe unos 12.000 reclamos por mes a través de su aplicación y de sus productores. Cada reclamo incluye datos de la póliza, del siniestro (fecha, lugar, tipo de daño, monto estimado), del taller elegido y la documentación (fotos, denuncia policial, presupuesto). Hoy un equipo de 8 analistas revisa a mano los reclamos de más de $2.000.000 y paga el resto en forma automática a los 5 días hábiles.

El área de siniestros estima que entre el 4 % y el 6 % de los reclamos tiene algún componente fraudulento: daños previos al contrato, presupuestos inflados o siniestros simulados. La empresa quiere un sistema de IA que marque los reclamos sospechosos para que los analistas los investiguen antes de pagar. Una investigación cuesta en promedio $80.000 en horas de analista; un fraude no detectado cuesta en promedio $1.500.000.

## Ejercicio 1. Diseño del sistema (20 puntos)

a) Formulá el objetivo del sistema en una o dos oraciones: qué decide, sobre qué casos y para quién. (3 puntos)

b) Proponé **dos métricas de negocio** y **dos métricas técnicas**. Para cada una, indicá cómo se calcula y por qué es relevante en este caso. (6 puntos)

c) Definí **dos requisitos no funcionales** medibles (por ejemplo de latencia, costo, privacidad o explicabilidad) y justificá el valor que elegís. (4 puntos)

d) Señalá **un riesgo de sesgo** concreto que podría introducir el sistema y proponé **cómo mitigarlo**. Indicá qué marco normativo de protección de datos personales aplica en Argentina y una obligación que impone a este sistema. (7 puntos)

## Ejercicio 2. Conocimiento y razonamiento (30 puntos)

### Parte A. Encadenamiento hacia adelante (15 puntos)

Un sistema experto de reglas de producción tiene esta base de conocimiento:

| Regla | Condición | Conclusión |
| --- | --- | --- |
| R1 | `poliza_nueva` Y `denuncia_tardia` | `patron_temporal_sospechoso` |
| R2 | `taller_observado` Y `sin_denuncia_policial` | `riesgo_documental` |
| R3 | `patron_temporal_sospechoso` Y `riesgo_documental` | `derivar_a_investigador` |
| R4 | `monto_alto` Y `poliza_nueva` | `revision_manual` |
| R5 | `derivar_a_investigador` | `suspender_pago_automatico` |

La memoria de trabajo contiene al inicio estos hechos sobre un reclamo: `poliza_nueva`, `denuncia_tardia`, `taller_observado` y `sin_denuncia_policial`.

a) Aplicá encadenamiento hacia adelante. Para cada ciclo, indicá las reglas que se pueden activar (conjunto conflicto), la regla que se dispara y los hechos nuevos. Usá como estrategia de resolución de conflictos el menor número de regla y no vuelvas a disparar una regla ya disparada. (8 puntos)

b) Indicá qué hechos contiene la memoria de trabajo al terminar y qué reglas no se dispararon, explicando por qué. (3 puntos)

c) Un analista pregunta: "¿Por qué se suspendió el pago?". Escribí la explicación que debería dar el sistema a partir de la traza de razonamiento. (4 puntos)

### Parte B. Red bayesiana (10 puntos)

La siguiente red bayesiana modela la relación entre el fraude y dos señales observables:

```
          Fraude (F)
          /        \
         v          v
Taller observado (T)   Denuncia tardía (D)
```

| Probabilidad | Valor |
| --- | --- |
| P(F = sí) | 0,05 |
| P(T = sí \| F = sí) | 0,60 |
| P(T = sí \| F = no) | 0,10 |
| P(D = sí \| F = sí) | 0,70 |
| P(D = sí \| F = no) | 0,20 |

a) Calculá P(F = sí | T = sí). Mostrá el cálculo de P(T = sí). (4 puntos)

b) Calculá P(F = sí | T = sí, D = sí). Indicá qué supuesto de independencia de la red usás para resolverlo. (6 puntos)

### Parte C. Arquitectura híbrida (5 puntos)

La aseguradora quiere sumar un asistente que le resuma cada reclamo sospechoso al analista. Usa un LLM con recuperación (RAG) sobre las condiciones de la póliza y un grafo con los reclamos, las pólizas y los talleres:

```
(:Reclamo {id, sospechoso})-[:REPARADO_EN]->(:Taller {nombre})
(:Reclamo)-[:DE_POLIZA]->(:Poliza {numero, fecha_alta})
```

a) Escribí una consulta en Cypher (o en SPARQL, con un esquema equivalente) que devuelva los talleres con más de 3 reclamos marcados como sospechosos, ordenados de mayor a menor. (2 puntos)

b) Indicá dónde ubicarías un guardrail basado en reglas en el flujo del asistente y escribí dos reglas concretas que debería aplicar. Explicá por qué no alcanza con pedírselo al LLM en el prompt. (3 puntos)

## Ejercicio 3. Aprendizaje automático aplicado (25 puntos)

Un integrante del equipo escribió este pipeline de entrenamiento:

```python
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score

df = pd.read_csv("reclamos.csv")
X = df.drop(columns=["fraude"])
y = df["fraude"]
num_cols = ["monto", "antiguedad_poliza_dias", "dias_hasta_denuncia"]

imp = SimpleImputer(strategy="median")
X[num_cols] = imp.fit_transform(X[num_cols])

X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

modelo = RandomForestClassifier(random_state=42)
modelo.fit(X_tr, y_tr)
print(average_precision_score(y_te, modelo.predict_proba(X_te)[:, 1]))
```

a) Identificá la **fuga de datos** del pipeline. Explicá por qué es una fuga y qué efecto tiene sobre la métrica informada. (6 puntos)

b) Reescribí el código para corregirla. Usá `Pipeline` de scikit-learn y explicá por qué tu versión evita la fuga también dentro de una validación cruzada. Indicá además qué tipo de partición usarías si los reclamos tienen fecha y el modelo se va a usar sobre reclamos futuros. (8 puntos)

c) Con el pipeline corregido se compararon dos modelos con validación cruzada estratificada de 5 particiones. Los resultados son:

| Modelo | PR-AUC en entrenamiento | PR-AUC en validación (media ± desvío) | ROC-AUC en validación (media ± desvío) | Latencia por predicción |
| --- | --- | --- | --- | --- |
| Regresión logística | 0,44 | 0,41 ± 0,02 | 0,83 ± 0,01 | 1 ms |
| Gradient boosting | 0,98 | 0,47 ± 0,09 | 0,86 ± 0,04 | 15 ms |

Elegí uno de los dos modelos para continuar y justificá tu elección. En la justificación, explicá por qué en este caso conviene mirar PR-AUC antes que exactitud (accuracy) y qué te dicen la diferencia entre entrenamiento y validación y el desvío de cada modelo. (11 puntos)

## Ejercicio 4. Puesta en producción (25 puntos)

a) Elegí un patrón de despliegue para el modelo: **por lotes** (por ejemplo, una corrida cada noche sobre los reclamos del día) o **en tiempo real** (una respuesta en el momento en que se carga el reclamo). Justificá la elección con los datos del caso y mencioná qué perderías con la otra opción. (6 puntos)

b) Definí el contrato de la API o del proceso por lotes: campos de entrada con su tipo y validación, campos de salida y respuestas ante errores. Podés escribirlo como JSON de ejemplo o como modelos de Pydantic. (7 puntos)

c) Indicá qué vas a monitorear en producción. Incluí al menos una métrica del servicio, una de calidad de datos, una de deriva y una de negocio, con el umbral que dispararía una alerta. (6 puntos)

d) Indicá cuándo reentrenarías el modelo y cómo pondrías en producción una versión nueva sin arriesgar los pagos (por ejemplo, despliegue en sombra o canary). Tené en cuenta que la etiqueta de fraude se confirma recién cuando termina una investigación, semanas después del reclamo. (6 puntos)
