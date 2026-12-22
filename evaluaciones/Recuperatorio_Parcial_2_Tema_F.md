# Desarrollo de sistemas de IA: recuperatorio del parcial 2, tema F

**Caso: auditoría de reintegros en una empresa de medicina prepaga**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El recuperatorio es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ítems de criterio no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 40 minutos; ejercicio 2, 40 minutos; ejercicio 3, 30 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una empresa de medicina prepaga recibe unos 20.000 pedidos de reintegro por mes: los afiliados pagan una consulta o una prestación a un profesional y piden que se les devuelva el dinero. Alrededor del 10 % de los pedidos son indebidos: prestaciones que el plan no cubre, montos inflados o facturas de prestaciones que no se hicieron. Un modelo estima, para cada pedido, la probabilidad calibrada p de que sea indebido. Con esa probabilidad, el sistema decide si paga el reintegro en forma automática o lo manda a auditoría.

Mandar a auditoría un pedido correcto cuesta $10.000, entre horas de auditor y la demora que sufre el afiliado. Pagar un pedido indebido cuesta en promedio $30.000. Tomá como costo cero los aciertos.

## Ejercicio 1. Automatización de la decisión (35 puntos)

a) Escribí el costo esperado de mandar el pedido a auditoría y el de pagarlo sin auditar, en función de p. Calculá el umbral de probabilidad a partir del cual conviene auditarlo. (6 puntos)

b) Para tres pedidos con p = 0,12, p = 0,30 y p = 0,65, calculá el costo esperado de cada acción e indicá qué decide el sistema. (4 puntos)

c) El área de prestaciones propone esta política: el sistema manda a auditoría en forma automática si p ≥ 0,60, paga sin auditar si p < 0,10, y un analista revisa los casos que quedan en el medio antes de decidir. Los pedidos de un mes se distribuyen así:

| Probabilidad | Pedidos por mes |
| --- | --- |
| p < 0,10 | 13.000 |
| 0,10 ≤ p < 0,25 | 3.500 |
| 0,25 ≤ p < 0,60 | 2.500 |
| p ≥ 0,60 | 1.000 |

¿Cuántos casos por mes revisa una persona? Si un analista revisa 30 casos por hora, ¿cuántas horas de revisión hacen falta? El área tiene dos analistas con 60 horas de revisión por mes cada uno: proponé una franja de revisión que entre en esa capacidad, justificala con el umbral de a) y nombrá un riesgo de la revisión humana con un control para reducirlo. (8 puntos)

d) Un agente aprende con Q-learning en qué orden conviene revisar los pedidos de la cola de auditoría. Tiene Q(s, a) = 0,5. Al tomar la acción a en el estado s recibe una recompensa r = 1 y pasa a un estado s' con max Q(s', a') = 2,0. Con α = 0,3 y γ = 0,95, calculá el nuevo valor de Q(s, a). Explicá qué representa α en este problema. (6 puntos)

e) Para un pedido, SHAP da un valor base de −1,9 en log-odds y estos aportes: `monto_sobre_promedio_del_prestador` +0,8; `prestador_fuera_de_cartilla` +0,5; `plan_basico` +0,3; `documentacion_completa` −0,6. Calculá la predicción en log-odds y en probabilidad. Indicá qué decide el sistema según el umbral de a) y según la franja que propusiste en c). Señalá si alguna de las variables merece una revisión desde la equidad y por qué. (6 puntos)

f) Indicá cinco datos que tiene que guardar el registro de cada decisión para poder auditarla después, y explicá para qué sirve uno de ellos ante el reclamo de un afiliado. (5 puntos)

## Ejercicio 2. Evaluación del modelo y del sistema (35 puntos)

### Parte A. Métricas (14 puntos)

En un conjunto de validación de 2.500 pedidos, 250 eran indebidos. El modelo, con el umbral elegido, marca 350 pedidos, y 200 de ellos eran indebidos.

a) Armá la matriz de confusión. (4 puntos)

b) Calculá precisión, exhaustividad (recall), F1 y exactitud (accuracy). (6 puntos)

c) Calculá la exactitud de un modelo que nunca marca ningún pedido. Explicá qué métrica usarías para comparar modelos antes de elegir el umbral, y por qué. (4 puntos)

### Parte B. Equidad (12 puntos)

En el mismo conjunto de validación, el equipo separa los pedidos según el plan del afiliado:

| Grupo | Pedidos | Indebidos reales | Marcados por el modelo | Marcados que eran indebidos |
| --- | --- | --- | --- | --- |
| Plan básico | 1.000 | 100 | 200 | 80 |
| Plan superior | 1.500 | 150 | 150 | 120 |

a) Calculá, para cada grupo, la tasa de selección, la tasa de verdaderos positivos y la tasa de falsos positivos. (6 puntos)

b) Indicá si se cumplen la paridad demográfica y la igualdad de oportunidades. Ser marcado significa que el reintegro se demora hasta que termina la auditoría: explicá qué criterio de equidad es el más adecuado en este caso y qué significa aquí la diferencia en la tasa de falsos positivos. Proponé una medida concreta. (6 puntos)

### Parte C. Prueba A/B (9 puntos)

La prepaga quiere probar si decidir con el modelo reduce la proporción de reintegros pagados que resultan indebidos, frente a la regla actual, que audita todos los pedidos de más de $150.000. La proporción se mide con una auditoría posterior sobre una muestra al azar de los reintegros pagados. Hoy es del 6 % y le interesa detectar una baja de 1,5 puntos (del 6 % al 4,5 %), con α = 0,05 y potencia 0,8. Cada día entran a la prueba 300 pedidos por grupo.

Usá la fórmula: n = (1,96 + 0,84)² × (p₁(1 − p₁) + p₂(1 − p₂)) / (p₁ − p₂)².

a) Calculá el tamaño de muestra por grupo y la duración de la prueba. Tené en cuenta que la auditoría posterior se completa 60 días después del pago. (5 puntos)

b) A los 6 días, una medición preliminar da un valor p de 0,01. Alguien propone cortar la prueba y lanzar el cambio. ¿Qué respondés? Indicá el criterio de decisión que fijarías antes de empezar y una métrica de resguardo. (4 puntos)

## Ejercicio 3. Adaptación (30 puntos)

a) Para cada situación, indicá el tipo de deriva (abrupta, gradual o recurrente) y si es una deriva de datos, porque cambia la distribución de las variables, o de concepto, porque cambia la relación entre las variables y que el pedido sea indebido. Justificá en una o dos oraciones. (9 puntos: 3 cada una)

1. Con la inflación, los montos de todas las prestaciones suben de a poco mes a mes. Para un pedido con el mismo monto relativo al promedio de su prestador, la proporción de indebidos no cambia.
2. A partir de una fecha, un grupo de prestadores empieza a facturar prestaciones que no se hicieron, con montos y documentación normales. Pedidos con el mismo perfil pasan a ser indebidos con más frecuencia.
3. Todos los años, en marzo y abril, suben los pedidos de reintegro de anteojos y ortodoncia por el comienzo de las clases, y en mayo vuelven a lo normal. Para un mismo tipo de pedido, la proporción de indebidos no cambia.

b) La prepaga prueba un modelo que aprende en línea: un árbol de Hoeffding con R = 1 y δ = 10⁻⁵. En una hoja, la mejor división le gana a la segunda por ΔG = 0,05. Con ε = √(R² · ln(1/δ) / (2n)), indicá si la hoja se divide cuando vio n = 2.000 ejemplos, y calculá cuántos ejemplos necesita como mínimo para dividirse con esa diferencia. (6 puntos)

c) Para vigilar la proporción de pedidos auditados que resultan indebidos hay que elegir un detector entre DDM, ADWIN y Page-Hinkley. Elegí uno y justificá la elección. Explicá qué cambia si se sube su nivel de alarma (por ejemplo, en DDM, de 3 a 4 desvíos). Solo se conoce la etiqueta de los pedidos auditados: explicá qué problema trae eso para medir y reentrenar el modelo, y cómo lo resolverías. (5 puntos)

d) La prepaga quiere que el sistema se ajuste solo cuando cambie el comportamiento de los pedidos indebidos. Tiene disponibles el detector elegido en c), un registro de modelos y Optuna para buscar hiperparámetros. Describí qué hace cada etapa del ciclo MAPE-K (monitorear, analizar, planificar y ejecutar) en este caso, y qué guarda la base de conocimiento. (6 puntos)

e) Definí el criterio para publicar un modelo nuevo, fijado de antemano y verificable, y proponé dos controles que eviten que el ajuste automático empeore el sistema. (4 puntos)
