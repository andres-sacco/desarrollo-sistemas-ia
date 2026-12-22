# Desarrollo de sistemas de IA: parcial 2, tema E

**Caso: prevención del abandono en una universidad a distancia**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 2 horas. El parcial es individual y escrito.
- Podés usar una hoja de fórmulas propia, escrita a mano. No se permiten otros materiales ni dispositivos.
- Justificá cada decisión de diseño. En los ítems de criterio no hay una única respuesta correcta: se corrige el fundamento.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 100 puntos. Se aprueba con 60 puntos.
- Tiempo sugerido: ejercicio 1, 40 minutos; ejercicio 2, 40 minutos; ejercicio 3, 30 minutos. Quedan 10 minutos para revisar.

## Contexto del caso

Una universidad a distancia tiene 6.000 estudiantes en el primer año de sus carreras. Cada cuatrimestre abandona alrededor del 17 % de ellos. Un modelo estima cada semana, para cada estudiante, la probabilidad calibrada p de que abandone antes de terminar el cuatrimestre. Con esa probabilidad, el sistema decide si un tutor lo contacta para ofrecerle apoyo.

Contactar a un estudiante que no iba a abandonar cuesta $18.000 en horas de tutor. No contactar a un estudiante que abandona cuesta en promedio $42.000 en cuotas perdidas. Tomá como costo cero los aciertos.

## Ejercicio 1. Automatización de la decisión (35 puntos)

a) Escribí el costo esperado de contactar al estudiante y el de no contactarlo, en función de p. Calculá el umbral de probabilidad a partir del cual conviene contactarlo. (6 puntos)

b) Para tres estudiantes con p = 0,15, p = 0,35 y p = 0,70, calculá el costo esperado de cada acción e indicá qué decide el sistema. (4 puntos)

c) La secretaría académica propone esta política: el sistema agenda el contacto en forma automática si p ≥ 0,60, no lo agenda si p < 0,15, y un tutor revisa los casos que quedan en el medio antes de decidir. Cada semana se evalúan los 6.000 estudiantes, que se distribuyen así:

| Probabilidad | Estudiantes por semana |
| --- | --- |
| p < 0,15 | 3.900 |
| 0,15 ≤ p < 0,30 | 900 |
| 0,30 ≤ p < 0,60 | 800 |
| p ≥ 0,60 | 400 |

¿Cuántos casos por semana revisa una persona? Si un tutor revisa 20 casos por hora, ¿cuántas horas de revisión hacen falta? La universidad tiene cuatro tutores con 10 horas de revisión por semana cada uno: proponé una franja de revisión que entre en esa capacidad, justificala con el umbral de a) y nombrá un riesgo de la revisión humana con un control para reducirlo. (8 puntos)

d) Un agente aprende con Q-learning qué tipo de mensaje enviar primero a cada estudiante. Tiene Q(s, a) = 3,0. Al tomar la acción a en el estado s recibe una recompensa r = −1 y pasa a un estado s' con max Q(s', a') = 2,5. Con α = 0,4 y γ = 0,8, calculá el nuevo valor de Q(s, a). Explicá qué representa γ en este problema. (6 puntos)

e) Para un estudiante, SHAP da un valor base de −1,6 en log-odds y estos aportes: `dias_sin_ingresar_al_campus` +1,1; `materias_desaprobadas` +0,4; `trabaja_mas_de_30_horas` +0,2; `entregas_a_tiempo` −0,7. Calculá la predicción en log-odds y en probabilidad. Indicá qué decide el sistema según el umbral de a) y según la franja que propusiste en c). Señalá si alguna de las variables merece una revisión desde la equidad y por qué. (6 puntos)

f) Indicá cinco datos que tiene que guardar el registro de cada decisión para poder auditarla después, y explicá para qué sirve uno de ellos. (5 puntos)

## Ejercicio 2. Evaluación del modelo y del sistema (35 puntos)

### Parte A. Métricas (14 puntos)

En un conjunto de validación de 1.500 estudiantes, 250 abandonaron. El modelo, con el umbral elegido, marca 300 estudiantes, y 175 de ellos abandonaron.

a) Armá la matriz de confusión. (4 puntos)

b) Calculá precisión, exhaustividad (recall), F1 y exactitud (accuracy). (6 puntos)

c) Calculá la exactitud de un modelo que nunca marca a ningún estudiante. Explicá qué métrica usarías para comparar modelos antes de elegir el umbral, y por qué. (4 puntos)

### Parte B. Equidad (12 puntos)

En el mismo conjunto de validación, el equipo separa a los estudiantes según trabajen más de 30 horas por semana:

| Grupo | Estudiantes | Abandonos reales | Marcados por el modelo | Marcados que abandonaron |
| --- | --- | --- | --- | --- |
| Trabaja más de 30 horas | 500 | 125 | 100 | 75 |
| No trabaja o trabaja menos | 1.000 | 125 | 200 | 100 |

a) Calculá, para cada grupo, la tasa de selección, la tasa de verdaderos positivos y la tasa de falsos positivos. (6 puntos)

b) Indicá si se cumplen la paridad demográfica y la igualdad de oportunidades. Ser marcado significa recibir el contacto de un tutor: explicá cuál de los dos criterios es más adecuado en este caso y qué significa aquí la diferencia en la tasa de verdaderos positivos. Proponé una medida concreta. (6 puntos)

### Parte C. Prueba A/B (9 puntos)

La universidad quiere probar si el contacto de tutores según el modelo reduce la proporción de estudiantes que pasan 30 días sin ingresar al campus, frente al apoyo actual, que solo responde consultas. Hoy esa proporción es del 20 % y le interesa detectar una baja de 4 puntos (del 20 % al 16 %), con α = 0,05 y potencia 0,8. Cada día entran a la prueba 150 estudiantes por grupo.

Usá la fórmula: n = (1,96 + 0,84)² × (p₁(1 − p₁) + p₂(1 − p₂)) / (p₁ − p₂)².

a) Calculá el tamaño de muestra por grupo y la duración de la prueba. Tené en cuenta que el resultado se mide a los 30 días de entrar a la prueba. (5 puntos)

b) A los 4 días, la diferencia entre los grupos da un valor p de 0,04. Alguien propone cortar la prueba y lanzar el cambio. ¿Qué respondés? Indicá el criterio de decisión que fijarías antes de empezar y una métrica de resguardo. (4 puntos)

## Ejercicio 3. Adaptación (30 puntos)

a) Para cada situación, indicá el tipo de deriva (abrupta, gradual o recurrente) y si es una deriva de datos, porque cambia la distribución de las variables, o de concepto, porque cambia la relación entre las variables y el abandono. Justificá en una o dos oraciones. (9 puntos: 3 cada una)

1. Al empezar el segundo cuatrimestre, la universidad cambia de plataforma de campus. La nueva cuenta también los ingresos desde la aplicación del celular, así que la variable `dias_sin_ingresar_al_campus` baja para todos. La relación entre la actividad real y el abandono no cambia.
2. A lo largo de tres años, la universidad agrega de a poco clases grabadas que se pueden ver sin entrar al campus. Para un mismo nivel de inactividad en el campus, la probabilidad de abandonar baja cuatrimestre a cuatrimestre.
3. Todos los años, en las semanas de exámenes finales de julio y diciembre, los estudiantes ingresan menos al campus y, para un mismo nivel de inactividad, abandonan menos que el resto del año. Al empezar las clases todo vuelve a lo normal.

b) La universidad prueba un modelo que aprende en línea: un árbol de Hoeffding con R = 1 y δ = 10⁻⁷. En una hoja, la mejor división le gana a la segunda por ΔG = 0,06. Con ε = √(R² · ln(1/δ) / (2n)), indicá si la hoja se divide cuando vio n = 2.500 ejemplos, y calculá cuántos ejemplos necesita como mínimo para dividirse con esa diferencia. (6 puntos)

c) Para vigilar el promedio diario de ingresos al campus hay que elegir un detector entre DDM, ADWIN y Page-Hinkley. Elegí uno y justificá la elección. Explicá qué cambia si se baja su umbral de alarma (por ejemplo, el λ de Page-Hinkley de 50 a 20). El abandono se conoce recién al terminar el cuatrimestre: indicá qué vigilarías mientras tanto para saber si el modelo sigue funcionando. (5 puntos)

d) La universidad quiere que el sistema se ajuste solo cuando cambie el comportamiento de los estudiantes. Tiene disponibles el detector elegido en c), un registro de modelos y Optuna para buscar hiperparámetros. Describí qué hace cada etapa del ciclo MAPE-K (monitorear, analizar, planificar y ejecutar) en este caso, y qué guarda la base de conocimiento. (6 puntos)

e) Definí el criterio para publicar un modelo nuevo, fijado de antemano y verificable, y proponé dos controles que eviten que el ajuste automático empeore el sistema. (4 puntos)
