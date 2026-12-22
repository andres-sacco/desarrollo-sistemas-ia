# Desarrollo de sistemas de IA: cuestionario 2, unidad 6

*Cuestionario de práctica para el parcial 2 (semana 14). No lleva nota. Se publica después de la clase de la semana 11, que cierra la unidad 6.*

**Caso: detección de reseñas falsas en un marketplace**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 30 minutos. Resolvelo solo, en papel y con reloj, como si fuera el parcial.
- Podés usar tu hoja de fórmulas del parcial. No se permiten otros materiales ni dispositivos.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 10 puntos. Con 6 o más, estás en condiciones de aprobar esta parte del parcial 2.

## Contexto del caso

Un marketplace quiere ocultar las reseñas falsas de sus productos. Un modelo marca como sospechosa cada reseña cuya probabilidad de ser falsa supera un umbral, y las reseñas marcadas no se muestran hasta que una persona las revisa.

## Ejercicio 1. Métricas de clasificación (4 puntos)

En un conjunto de validación de 1.000 reseñas hay 100 falsas. El modelo marca 120 reseñas, y 70 de ellas son falsas.

a) Armá la matriz de confusión. (1 punto)

b) Calculá precisión, exhaustividad (recall), F1 y exactitud (accuracy). (2 puntos)

c) Calculá la exactitud de un modelo que nunca marca ninguna reseña. Explicá qué métrica usarías para comparar modelos antes de elegir el umbral, y por qué. (1 punto)

## Ejercicio 2. Equidad entre grupos (3 puntos)

En otro conjunto, el equipo separa las reseñas según el vendedor tenga menos de un año en el marketplace (nuevo) o más (antiguo):

| Grupo | Reseñas | Falsas reales | Marcadas por el modelo | Marcadas que son falsas |
| --- | --- | --- | --- | --- |
| Vendedor nuevo | 200 | 40 | 50 | 30 |
| Vendedor antiguo | 800 | 60 | 70 | 40 |

a) Calculá, para cada grupo, la tasa de selección, la tasa de verdaderos positivos y la tasa de falsos positivos. (1,5 puntos)

b) Indicá si se cumplen la paridad demográfica y la igualdad de oportunidades. Explicá cuál de los dos criterios es más adecuado en este caso y qué te preocupa de la tasa de falsos positivos. Proponé una medida concreta. (1,5 puntos)

## Ejercicio 3. Prueba A/B (3 puntos)

El marketplace quiere probar si ocultar las reseñas marcadas reduce la proporción de compras con un reclamo posterior. Hoy esa proporción es del 10 %, y le interesa detectar una baja de 2 puntos (del 10 % al 8 %), con α = 0,05 y potencia 0,8. Por día entran 400 compradores nuevos a cada grupo.

Usá la fórmula de la clase: n = (1,96 + 0,84)² × (p₁(1 − p₁) + p₂(1 − p₂)) / (p₁ − p₂)².

a) Calculá el tamaño de muestra por grupo y la duración de la prueba. Justificá la duración que elegís. (1,5 puntos)

b) A los 4 días, la diferencia entre los grupos da un valor p de 0,03. Alguien propone cortar la prueba y lanzar el cambio. ¿Qué respondés? Indicá el criterio de decisión que fijarías antes de empezar y una métrica de resguardo. (1,5 puntos)
