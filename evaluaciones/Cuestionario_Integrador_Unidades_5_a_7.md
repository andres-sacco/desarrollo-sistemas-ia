# Desarrollo de sistemas de IA: cuestionario integrador, unidades 5 a 7

*Cuestionario de práctica para el parcial 2 (semana 14). No lleva nota. Se publica después de la clase de la semana 13, para repasar las tres unidades juntas.*

**Caso: mantenimiento preventivo de una flota de colectivos**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 45 minutos. Resolvelo solo, en papel y con reloj, como si fuera el parcial.
- Podés usar tu hoja de fórmulas del parcial. No se permiten otros materiales ni dispositivos.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 10 puntos. Con 6 o más, estás en condiciones de aprobar el parcial 2.

## Contexto del caso

Una empresa de colectivos tiene 500 unidades. Cada mes, un modelo estima la probabilidad calibrada p de que cada unidad tenga una falla mecánica en servicio durante el mes siguiente. Con esa estimación, el sistema decide qué unidades pasan por el taller para un mantenimiento preventivo.

Un mantenimiento preventivo innecesario cuesta $300.000. Una falla en servicio cuesta en promedio $1.200.000, entre la reparación, el auxilio y el servicio perdido. Tomá como costo cero los aciertos.

## Ejercicio 1. Decisión automatizada (unidad 5, 3,5 puntos)

a) Calculá el umbral de probabilidad a partir del cual conviene mandar una unidad al taller. (1 punto)

b) Para dos unidades con p = 0,15 y p = 0,40, calculá el costo esperado de cada acción e indicá qué decide el sistema. (1 punto)

c) El jefe de taller quiere revisar las unidades dudosas antes de decidir. Proponé una franja de escalamiento, explicá qué criterio usaste para fijarla y qué tiene que quedar registrado de cada decisión. (1,5 puntos)

## Ejercicio 2. Evaluación del modelo (unidad 6, 3,5 puntos)

En un mes de validación, 50 de las 500 unidades fallaron. El modelo marcó 80 unidades, y 40 de ellas fallaron.

a) Armá la matriz de confusión y calculá precisión, exhaustividad, F1 y exactitud. (2 puntos)

b) Explicá qué mide el puntaje de Brier y por qué importa que el modelo esté calibrado para usar el umbral del ejercicio 1. Indicá cómo lo calibrarías si no lo estuviera. (1,5 puntos)

## Ejercicio 3. Adaptación (unidad 7, 3 puntos)

La empresa incorpora, de a poco a lo largo de un año, colectivos eléctricos que fallan por motivos distintos que los diésel.

a) Indicá qué tipo de deriva es y si es de datos, de concepto o ambas. Justificá. (1 punto)

b) Describí un ciclo MAPE-K para este sistema: qué hace cada etapa, qué guarda la base de conocimiento y con qué criterio se publica un modelo nuevo. (2 puntos)
