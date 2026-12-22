# Desarrollo de sistemas de IA: rúbrica del trabajo práctico

## Cómo se usa

Cada entrega se califica de 1 a 10 sumando los puntos de sus criterios. Cada criterio tiene cuatro niveles:

| Nivel | Porcentaje del puntaje del criterio | Descripción general |
| --- | --- | --- |
| Excelente | 100 % | Completo, correcto y justificado; muestra criterio propio |
| Bueno | 75 % | Completo y correcto, con justificaciones parciales o detalles menores |
| Suficiente | 50 % | Cumple lo mínimo, con errores que no invalidan el resultado |
| Insuficiente | 0 % a 25 % | Falta, no funciona o tiene errores conceptuales graves |

Las tablas de las entregas 1 a 3 describen los niveles Excelente, Suficiente e Insuficiente; Bueno corresponde a un trabajo entre Excelente y Suficiente. Las entregas 4 y 5, que pesan más, describen también el nivel Bueno.

Una entrega se aprueba con 4 o más. Se desaprueba aunque sume 4 si tiene alguno de estos problemas:

- el sistema no corre siguiendo el README (desde la entrega 3);
- hay fuga de datos en la evaluación del modelo (desde la entrega 2);
- hay texto o código copiado sin citar.

### Contribución individual

En cada entrega, el docente revisa en el historial de Git qué aportó cada integrante. Si alguien no tiene commits con contenido propio en una entrega (código, informe o pruebas), se le pide una explicación por escrito en los 7 días siguientes. Si la explicación no alcanza, su nota en esa entrega es la del grupo multiplicada por 0,5. Trabajar en pareja frente a una sola computadora está permitido si se indica con un `Co-authored-by` en el commit.

La nota del TP es el promedio ponderado: entrega 1, 10 %; entrega 2, 20 %; entrega 3, 20 %; entrega 4, 20 %; entrega 5, 30 %.

## Entrega 1. Propuesta y diseño

| Criterio | Puntos | Excelente | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- |
| Problema y justificación del uso de IA | 2 | Decisión concreta, frecuencia y costo actual cuantificados; compara con una alternativa sin IA | Problema claro pero sin cuantificar o sin comparar alternativas | Problema vago o que no requiere IA |
| Requisitos | 1,5 | Funcionales y no funcionales medibles, con valores justificados | Requisitos presentes, algunos sin valor medible | Lista genérica o sin requisitos no funcionales |
| Métricas | 2 | Dos de negocio y dos técnicas, definidas, con umbral de éxito y relación entre ellas | Métricas correctas sin umbral o sin relación con el negocio | Métricas inadecuadas (por ejemplo, exactitud con clases muy desbalanceadas) |
| Datos | 1,5 | Fuente, licencia, volumen, etiqueta, calidad y estrategia de partición | Datos identificados con análisis incompleto | Sin datos accesibles o de uso no permitido |
| Arquitectura | 1,5 | C4 de contexto y de contenedores coherentes y al menos un ADR bien argumentado | Diagramas presentes con inconsistencias menores | Sin diagramas o diagramas que no corresponden al sistema |
| Riesgos éticos y legales | 1 | Sesgos concretos, datos personales y nivel de riesgo analizados con mitigaciones | Riesgos mencionados sin mitigación | Sin análisis |
| Repositorio y plan | 0,5 | Repositorio con estructura, README y plan con responsables | Repositorio creado, plan incompleto | Sin repositorio |

## Entrega 2. Conocimiento y modelo base

| Criterio | Puntos | Excelente | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- |
| Componente de conocimiento | 2,5 | Funciona, está probado, explica su razonamiento, aporta algo que el modelo no resuelve y, si son reglas, tiene al menos 10 y su base está verificada | Funciona pero su aporte o su explicación es débil | No funciona o es decorativo |
| Pipeline de datos | 2 | Pipeline reproducible, sin fuga, con partición justificada (temporal si corresponde) | Pipeline correcto con justificación parcial | Hay fuga de datos o pasos manuales no reproducibles |
| Modelos y comparación | 2,5 | Referencia y tres o más candidatos con validación cruzada, métricas adecuadas y análisis de sobreajuste | Comparación correcta sin análisis de varianza o de sobreajuste | Menos de tres modelos o comparación sobre el conjunto de entrenamiento |
| Seguimiento con MLflow | 1,5 | Todas las corridas registradas con parámetros, métricas y artefactos; mejor modelo en el registro | Registro incompleto | Sin seguimiento de experimentos |
| Informe | 1,5 | Claro, con tabla de resultados, elección justificada e integración con el conocimiento explicada | Resultados presentes con justificación débil | Informe ausente o que no coincide con el código |

## Entrega 3. Servicio en producción

| Criterio | Puntos | Excelente | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- |
| API y contratos | 2 | Endpoints de predicción y salud, validación Pydantic completa, errores bien manejados y versión del modelo en la respuesta | API funcional con validación parcial | No funciona o acepta entradas inválidas sin control |
| Contenedor | 1,5 | Imagen reproducible y liviana que levanta con un comando, sin secretos en la imagen | Funciona con pasos manuales adicionales | No construye o no levanta |
| Pruebas | 2 | Pruebas de datos, contrato y desempeño mínimo del modelo, todas pasan | Algunas pruebas, cobertura baja | Sin pruebas o fallan |
| Integración continua | 1 | Workflow que corre las pruebas en cada push y falla cuando corresponde | Workflow presente con pasos incompletos | Sin CI |
| Versionado | 1,5 | Datos con DVC, modelo en el registro, trazabilidad de qué datos y código generaron el modelo servido | Versionado parcial | Sin versionado de datos ni de modelos |
| Observabilidad e informe | 2 | Logs estructurados, métricas del servicio, patrón de despliegue justificado y costo por predicción estimado | Logs presentes, informe incompleto | Sin logs o sin informe |

## Entrega 4. Decisión y evaluación

| Criterio | Puntos | Excelente | Bueno | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- | --- |
| Motor de decisión | 2 | Umbrales derivados de la matriz de costos con el cálculo explicado; reglas y modelo integrados de forma coherente | Umbrales derivados de los costos, con el cálculo poco explicado o la integración con las reglas sin justificar | Umbrales razonables sin derivación formal | Umbral por defecto (0,5) sin justificación |
| Humano en el circuito | 1 | Franja de escalamiento definida con criterio y volumen estimado | Franja con criterio y volumen estimado, sin contrastarlo con la capacidad de las personas | Escalamiento presente sin estimar su volumen | Sin escalamiento |
| Registro y explicación | 1,5 | Cada decisión con entrada, versión, reglas activadas y explicación SHAP consultable | Registro completo con la explicación SHAP guardada pero difícil de consultar | Registro incompleto o explicación global solamente | Sin registro de decisiones |
| Métricas y diseño experimental | 2 | Métricas adecuadas con intervalos de confianza, curvas y calibración analizadas y corregidas si hace falta | Métricas, intervalos y curvas correctos; calibración medida pero no corregida cuando hacía falta | Métricas correctas sin intervalos o sin calibración | Conclusiones sin sustento estadístico |
| Equidad y robustez | 2 | Análisis por grupos con métrica justificada, compromisos discutidos y pruebas de robustez | Equidad y robustez analizadas, sin discutir los compromisos entre métricas | Análisis de un solo aspecto | Sin análisis |
| Plan de prueba A/B | 1,5 | Hipótesis, métrica primaria, tamaño de muestra calculado, duración y criterio de decisión | Plan completo con la duración sin justificar o sin métricas de resguardo | Plan presente sin tamaño de muestra o sin criterio | Sin plan |

Si el sistema usa un LLM o un RAG, su evaluación forma parte del criterio "Métricas y diseño experimental".

## Entrega 5. Adaptación y cierre

### Producto del grupo (7 puntos)

| Criterio | Puntos | Excelente | Bueno | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- | --- |
| Deriva simulada y detección | 1,5 | Deriva abrupta y gradual simuladas, detector con parámetros justificados y tiempos de detección medidos | Las dos derivas detectadas, con los parámetros justificados pero sin medir el retraso de la detección | Una sola deriva o parámetros sin justificar | Sin detección |
| Ciclo MAPE-K | 2 | Las cuatro fases y la base de conocimiento implementadas; el modelo nuevo se promueve solo si supera al actual con un criterio definido de antemano | Las cuatro fases y el criterio de promoción, con una base de conocimiento que no guarda el historial de decisiones | Ciclo parcial o con promoción automática sin control | Sin ciclo de adaptación |
| Funcionamiento de punta a punta | 1,5 | Todo el sistema corre desde cero con el README y reproduce los resultados | Corre desde cero; algún resultado difiere un poco de lo informado y se explica por qué | Corre con intervención manual menor | No corre |
| Informe final | 2 | Integra todas las entregas, con decisiones, resultados, límites, riesgos y trabajo futuro, y es coherente con el código | Completo y coherente con el código, con límites o riesgos tratados en forma superficial | Completo con secciones débiles | Incompleto o inconsistente con lo entregado |

### Defensa oral (3 puntos, por integrante)

| Criterio | Puntos | Excelente | Bueno | Suficiente | Insuficiente |
| --- | --- | --- | --- | --- | --- |
| Exposición y demostración | 1 | Clara, dentro de los 15 minutos, demostración en vivo que funciona | Clara y a tiempo; la demostración funciona con un tropiezo que se resuelve | Clara con problemas menores de tiempo o de demostración | Desordenada o sin demostración |
| Respuestas individuales | 2 | Explica y justifica cualquier parte del sistema, incluso las que no programó; reconoce límites | Explica todo el sistema, pero justifica con dificultad alguna decisión que no tomó | Explica su parte con dificultades en el resto | No puede explicar partes centrales del sistema |

Si un integrante obtiene 0 en "Respuestas individuales", su entrega 5 queda desaprobada aunque la del grupo esté aprobada, y debe rendir una defensa individual en la semana 16, antes del cierre de actas.

## Planilla de corrección

Para cada entrega, el docente completa esta planilla y la sube como comentario en el repositorio:

| Criterio | Nivel | Puntos | Comentario |
| --- | --- | --- | --- |
| ... | Excelente, Bueno, Suficiente o Insuficiente | ... | Qué está bien y qué corregir para la próxima entrega |
| **Total** | | **/ 10** | |
