# Desarrollo de sistemas de IA: parcial 2, tema D

**Caso: retención de clientes en una empresa de telefonía móvil**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El parcial es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ítems de criterio no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 40 minutos; ejercicio 2, 40 minutos; ejercicio 3, 30 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una empresa de telefonía móvil tiene 1.200.000 clientes con abono mensual. Cada mes se da de baja alrededor del 5 % de ellos. Un modelo estima, para cada cliente, la probabilidad calibrada p de que se dé de baja en los próximos 30 días. Con esa probabilidad, el sistema decide si le ofrece un descuento de retención.

Ofrecer el descuento a un cliente que no se iba a ir cuesta $6.000, porque la empresa resigna ese ingreso sin necesidad. No ofrecerlo a un cliente que se va cuesta en promedio $24.000 en ingresos perdidos. Tomá como costo cero los aciertos.

## Ejercicio 1. Automatización de la decisión (35 puntos)

a) Escribí el costo esperado de ofrecer el descuento y el de no ofrecerlo, en función de p. Calculá el umbral de probabilidad a partir del cual conviene ofrecerlo. (6 puntos)

b) Para tres clientes con p = 0,10, p = 0,30 y p = 0,55, calculá el costo esperado de cada acción e indicá qué decide el sistema. (4 puntos)

c) El área comercial propone esta política: el sistema ofrece el descuento en forma automática si p ≥ 0,50, no lo ofrece si p < 0,10, y un ejecutivo de retención revisa los casos que quedan en el medio. Cada mes se evalúan 50.000 clientes, que se distribuyen así:

| Probabilidad | Clientes por mes |
| --- | --- |
| p < 0,10 | 30.000 |
| 0,10 ≤ p < 0,20 | 9.000 |
| 0,20 ≤ p < 0,50 | 7.000 |
| p ≥ 0,50 | 4.000 |

¿Cuántos casos por mes revisa una persona? Si un ejecutivo revisa 40 casos por hora, ¿cuántas horas de revisión hacen falta? El área tiene tres ejecutivos con 80 horas de revisión por mes cada uno: proponé una franja de revisión que entre en esa capacidad, justificala con el umbral de a) y nombrá un riesgo de la revisión humana con un control para reducirlo. (8 puntos)

d) Un agente aprende con Q-learning en qué momento del ciclo de facturación conviene contactar a cada cliente. Tiene Q(s, a) = 1,5. Al tomar la acción a en el estado s recibe una recompensa r = 2 y pasa a un estado s' con max Q(s', a') = 4,0. Con α = 0,2 y γ = 0,9, calculá el nuevo valor de Q(s, a). Explicá qué representa γ en este problema. (6 puntos)

e) Para un cliente, SHAP da un valor base de −2,2 en log-odds y estos aportes: `reclamos_ultimo_mes` +0,9; `meses_sin_cambiar_plan` +0,6; `antiguedad_anios` −0,4; `mayor_de_65` +0,3. Calculá la predicción en log-odds y en probabilidad. Indicá qué decide el sistema según el umbral de a) y según la franja que propusiste en c). Señalá si alguna de las variables merece una revisión desde la equidad y por qué. (6 puntos)

f) Indicá cinco datos que tiene que guardar el registro de cada decisión para poder auditarla después, y explicá para qué sirve uno de ellos. (5 puntos)

## Ejercicio 2. Evaluación del modelo y del sistema (35 puntos)

### Parte A. Métricas (14 puntos)

En un conjunto de validación de 2.000 clientes, 300 se dieron de baja. El modelo, con el umbral elegido, marca 400 clientes, y 210 de ellos se dieron de baja.

a) Armá la matriz de confusión. (4 puntos)

b) Calculá precisión, exhaustividad (recall), F1 y exactitud (accuracy). (6 puntos)

c) Calculá la exactitud de un modelo que nunca marca a ningún cliente. Explicá qué métrica usarías para comparar modelos antes de elegir el umbral, y por qué. (4 puntos)

### Parte B. Equidad (12 puntos)

En el mismo conjunto de validación, el equipo separa a los clientes según tengan 65 años o más:

| Grupo | Clientes | Bajas reales | Marcados por el modelo | Marcados que se dieron de baja |
| --- | --- | --- | --- | --- |
| 65 años o más | 400 | 60 | 100 | 40 |
| Menos de 65 años | 1.600 | 240 | 300 | 170 |

a) Calculá, para cada grupo, la tasa de selección, la tasa de verdaderos positivos y la tasa de falsos positivos. (6 puntos)

b) Indicá si se cumplen la paridad demográfica y la igualdad de oportunidades. Ser marcado significa recibir un descuento: explicá cuál de los dos criterios es más adecuado en este caso y qué significa aquí la diferencia en la tasa de falsos positivos. Proponé una medida concreta. (6 puntos)

### Parte C. Prueba A/B (9 puntos)

La empresa quiere probar si ofrecer el descuento según el modelo reduce la baja a 30 días frente a la política actual, que no ofrece descuentos. Hoy la baja a 30 días es del 5 % y le interesa detectar una baja de 1 punto (del 5 % al 4 %), con α = 0,05 y potencia 0,8. Cada día entran a la prueba 600 clientes por grupo.

Usá la fórmula: n = (1,96 + 0,84)² × (p₁(1 − p₁) + p₂(1 − p₂)) / (p₁ − p₂)².

a) Calculá el tamaño de muestra por grupo y la duración de la prueba. Tené en cuenta que la baja se mide a los 30 días de entrar a la prueba. (5 puntos)

b) A los 5 días, la diferencia entre los grupos da un valor p de 0,02. Alguien propone cortar la prueba y lanzar el cambio. ¿Qué respondés? Indicá el criterio de decisión que fijarías antes de empezar y una métrica de resguardo. (4 puntos)

## Ejercicio 3. Adaptación (30 puntos)

a) Para cada situación, indicá el tipo de deriva (abrupta, gradual o recurrente) y si es una deriva de datos, porque cambia la distribución de las variables, o de concepto, porque cambia la relación entre las variables y la baja. Justificá en una o dos oraciones. (9 puntos: 3 cada una)

1. El 1 de abril un competidor lanza un plan ilimitado a mitad de precio. Desde ese día, clientes con el mismo perfil de uso y de reclamos se dan de baja más que antes.
2. Durante un año crece de a poco la proporción de clientes que contratan por la aplicación, que son más jóvenes que los que contratan en un local. Para un mismo perfil, la tasa de baja no cambia.
3. Todos los años, en enero y febrero, clientes con el mismo perfil se dan de baja más que el resto del año, y en marzo la tasa vuelve a lo normal.

b) La empresa prueba un modelo que aprende en línea: un árbol de Hoeffding con R = 1 y δ = 10⁻⁶. En una hoja, la mejor división le gana a la segunda por ΔG = 0,04. Con ε = √(R² · ln(1/δ) / (2n)), indicá si la hoja se divide cuando vio n = 3.000 ejemplos, y calculá cuántos ejemplos necesita como mínimo para dividirse con esa diferencia. (6 puntos)

c) Para vigilar el error del modelo hay que elegir un detector entre DDM, ADWIN y Page-Hinkley. Elegí uno y justificá la elección. Explicá qué cambia si se baja su parámetro de sensibilidad (por ejemplo, el δ de ADWIN de 0,002 a 0,0001). La baja se conoce recién 30 días después de la predicción: indicá qué vigilarías mientras tanto. (5 puntos)

d) La empresa quiere que el sistema se ajuste solo cuando cambie el comportamiento de las bajas. Tiene disponibles el detector elegido en c), un registro de modelos y Optuna para buscar hiperparámetros. Describí qué hace cada etapa del ciclo MAPE-K (monitorear, analizar, planificar y ejecutar) en este caso, y qué guarda la base de conocimiento. (6 puntos)

e) Definí el criterio para publicar un modelo nuevo, fijado de antemano y verificable, y proponé dos controles que eviten que el ajuste automático empeore el sistema. (4 puntos)
