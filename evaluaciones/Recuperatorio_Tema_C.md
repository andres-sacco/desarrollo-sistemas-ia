# Desarrollo de sistemas de IA: recuperatorio del parcial, tema C

**Caso: ausencias a turnos en una red de centros de salud**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El recuperatorio es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ejercicios 1 y 4 no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 20 minutos; ejercicio 2, 35 minutos; ejercicio 3, 30 minutos; ejercicio 4, 25 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una red de 14 centros de salud da unos 40.000 turnos por mes en 25 especialidades. El 18 % de los pacientes no se presenta al turno y no avisa. Cada turno perdido es una consulta que otro paciente en lista de espera no pudo usar. Hoy se envía el mismo recordatorio por SMS a todos los pacientes 48 horas antes.

La red quiere un sistema de IA que estime, el día anterior a cada turno, la probabilidad de que el paciente no se presente. Con esa estimación quiere decidir a quién llamar por teléfono para confirmar (cada llamada cuesta $1.500 en horas de operador) y en qué agendas habilitar un sobreturno. Un sobreturno innecesario genera demoras y quejas; un turno perdido cuesta en promedio $25.000.

## Ejercicio 1. Diseño del sistema (20 puntos)

a) Formulá el objetivo del sistema en una o dos oraciones: qué decide, sobre qué casos y para quién. (3 puntos)

b) Proponé **dos métricas de negocio** y **dos métricas técnicas**. Para cada una, indicá cómo se calcula y por qué es relevante en este caso. (6 puntos)

c) Definí **dos requisitos no funcionales** medibles (por ejemplo de tiempo de procesamiento, costo, privacidad o explicabilidad) y justificá el valor que elegís. (4 puntos)

d) Señalá **un riesgo de sesgo** concreto que podría introducir el sistema y proponé **cómo mitigarlo**. Indicá qué marco normativo de protección de datos personales aplica en Argentina y una obligación que impone a este sistema, teniendo en cuenta que maneja datos de salud. (7 puntos)

## Ejercicio 2. Conocimiento y razonamiento (30 puntos)

### Parte A. Encadenamiento hacia adelante (15 puntos)

Un sistema experto de reglas de producción tiene esta base de conocimiento:

| Regla | Condición | Conclusión |
| --- | --- | --- |
| R1 | `anticipacion_mayor_30d` Y `sin_confirmacion` | `riesgo_ausencia_alto` |
| R2 | `ausencias_previas_2_o_mas` | `riesgo_ausencia_alto` |
| R3 | `riesgo_ausencia_alto` Y `especialidad_con_lista_espera` | `sobreturno_permitido` |
| R4 | `riesgo_ausencia_alto` | `llamar_para_confirmar` |
| R5 | `paciente_internado` | `cancelar_turno` |

La memoria de trabajo contiene al inicio estos hechos sobre un turno: `anticipacion_mayor_30d`, `sin_confirmacion`, `ausencias_previas_2_o_mas` y `especialidad_con_lista_espera`.

a) Aplicá encadenamiento hacia adelante. Para cada ciclo, indicá las reglas que se pueden activar (conjunto conflicto), la regla que se dispara y los hechos nuevos. Una regla solo se activa si su conclusión todavía no está en la memoria de trabajo. Resolvé los conflictos eligiendo el menor número de regla. (8 puntos)

b) Indicá qué hechos contiene la memoria de trabajo al terminar y qué reglas no se dispararon, explicando por qué. (3 puntos)

c) Si se usara encadenamiento hacia atrás con la meta `sobreturno_permitido`, ¿qué reglas se evaluarían y en qué orden? ¿Cuál de los dos métodos conviene para este sistema, que procesa todos los turnos del día siguiente? Justificá. (4 puntos)

### Parte B. Red bayesiana (10 puntos)

La siguiente red bayesiana modela la ausencia a un turno:

```
Anticipación larga (L)      Sin confirmación (R)
              \               /
               v             v
               Ausencia (A)
```

| Probabilidad | Valor |
| --- | --- |
| P(L = sí) | 0,30 |
| P(R = sí) | 0,40 |
| P(A = sí \| L = sí, R = sí) | 0,50 |
| P(A = sí \| L = sí, R = no) | 0,20 |
| P(A = sí \| L = no, R = sí) | 0,25 |
| P(A = sí \| L = no, R = no) | 0,05 |

a) Calculá P(A = sí), la probabilidad de ausencia de un turno cualquiera. (4 puntos)

b) Calculá P(L = sí | A = sí). Explicá por qué L y R son independientes en la red, pero dejan de serlo cuando se observa A. (6 puntos)

### Parte C. Arquitectura híbrida (5 puntos)

La red quiere un asistente que conteste las consultas de los pacientes sobre la preparación para sus estudios. Usa un LLM con recuperación (RAG) sobre los instructivos de cada estudio y un grafo con los turnos:

```
(:Paciente {id, ausencias_previas})-[:TIENE]->(:Turno {fecha, estado})
(:Turno)-[:DE_ESPECIALIDAD]->(:Especialidad {nombre, lista_espera})
```

a) Escribí una consulta en Cypher (o en SPARQL, con un esquema equivalente) que devuelva los turnos pendientes de pacientes con 2 o más ausencias previas en especialidades con lista de espera. (2 puntos)

b) Indicá dónde ubicarías un guardrail basado en reglas en el flujo del asistente y escribí dos reglas concretas que debería aplicar. Explicá por qué no alcanza con pedírselo al LLM en el prompt. (3 puntos)

## Ejercicio 3. Aprendizaje automático aplicado (25 puntos)

Un integrante del equipo escribió este pipeline de entrenamiento:

```python
import pandas as pd
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

df = pd.read_csv("turnos.csv")
X = df.drop(columns=["ausente"])   # 120 variables numéricas
y = df["ausente"]

sel = SelectKBest(f_classif, k=15)
X_sel = sel.fit_transform(X, y)

X_tr, X_te, y_tr, y_te = train_test_split(
    X_sel, y, test_size=0.2, stratify=y, random_state=42)

modelo = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
print(roc_auc_score(y_te, modelo.predict_proba(X_te)[:, 1]))
```

a) Identificá la **fuga de datos** del pipeline. Explicá por qué es una fuga y qué efecto tiene sobre la métrica informada. (6 puntos)

b) Reescribí el código para corregirla. Usá `Pipeline` de scikit-learn y explicá por qué tu versión evita la fuga también dentro de una validación cruzada. Indicá además qué tipo de partición usarías si los turnos tienen fecha y el modelo se va a usar sobre turnos futuros. (8 puntos)

c) Con el pipeline corregido se compararon dos modelos con validación cruzada de 5 particiones. Los resultados son:

| Modelo | ROC-AUC en entrenamiento | ROC-AUC en validación (media ± desvío) | Brier en validación | Tiempo de predicción de 2.000 turnos |
| --- | --- | --- | --- | --- |
| Regresión logística | 0,73 | 0,72 ± 0,01 | 0,128 | 0,2 s |
| Gradient boosting | 0,93 | 0,76 ± 0,02 | 0,141 | 3 s |

Elegí uno de los dos modelos para continuar y justificá tu elección. En la justificación, explicá qué mide el puntaje de Brier, por qué importa que las probabilidades estén calibradas si se decide a quién llamar según un umbral de costo, y qué harías para mejorar el modelo que no elegiste. (11 puntos)

## Ejercicio 4. Puesta en producción (25 puntos)

a) Elegí un patrón de despliegue (por lotes, en tiempo real o streaming) y justificá la elección con los datos del caso. Mencioná qué perderías con otra opción. (6 puntos)

b) Definí el contrato de entrada y salida del componente: campos con su tipo y validación, campos de salida y manejo de registros inválidos. Podés escribirlo como JSON de ejemplo o como modelos de Pydantic. (7 puntos)

c) Indicá qué vas a monitorear en producción. Incluí al menos una métrica de la ejecución, una de calidad de datos, una de deriva y una de negocio, con el umbral que dispararía una alerta. (6 puntos)

d) Indicá cuándo reentrenarías el modelo y cómo pondrías en producción una versión nueva. Tené en cuenta que las llamadas de confirmación cambian el comportamiento de los pacientes que reciben la llamada, y por lo tanto los datos con los que se reentrena. (6 puntos)
