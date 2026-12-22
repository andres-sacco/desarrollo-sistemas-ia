# Desarrollo de sistemas de IA: cuestionario 3, unidad 7

*Cuestionario de práctica para el parcial 2 (semana 14). No lleva nota. Se publica después de la clase de la semana 12, que da la unidad 7.*

**Caso: pedidos demorados en una aplicación de delivery**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 30 minutos. Resolvelo solo, en papel y con reloj, como si fuera el parcial.
- Podés usar tu hoja de fórmulas del parcial. No se permiten otros materiales ni dispositivos.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 10 puntos. Con 6 o más, estás en condiciones de aprobar esta parte del parcial 2.

## Contexto del caso

Una aplicación de delivery predice, al confirmar cada pedido, si va a llegar más de 15 minutos tarde. Con esa predicción ajusta el tiempo que le promete al cliente. El modelo aprende en línea, de a un pedido por vez, a medida que se conoce la hora real de entrega.

## Ejercicio 1. Tipos de deriva (3 puntos)

Para cada situación, indicá el tipo de deriva (abrupta, gradual o recurrente) y si es una deriva de datos, porque cambia la distribución de las variables, o de concepto, porque cambia la relación entre las variables y la demora. Justificá en una oración. (1 punto cada una)

a) Desde el 1 de marzo, una ordenanza prohíbe las motos en el microcentro y los repartidores pasan a usar bicicleta. Para la misma distancia y la misma hora, los pedidos tardan más.

b) Durante seis meses crece de a poco la proporción de pedidos desde barrios periféricos, más lejos de los locales. Para una misma distancia, la demora no cambia.

c) Todos los años, en las dos semanas de las fiestas, las demoras suben para los mismos pedidos y en enero vuelven a lo normal.

## Ejercicio 2. Aprendizaje online y detección (3 puntos)

a) El modelo es un árbol de Hoeffding con R = 1 y δ = 10⁻⁷. En una hoja, la mejor división le gana a la segunda por ΔG = 0,05. Con ε = √(R² · ln(1/δ) / (2n)), indicá si la hoja se divide cuando vio n = 2.000 ejemplos, y calculá cuántos ejemplos necesita como mínimo para dividirse con esa diferencia. (1,5 puntos)

b) El sistema vigila el error con ADWIN. Explicá qué cambia si se baja el parámetro δ de 0,002 a 0,0001. (0,75 puntos)

c) Explicá por qué, en la evaluación prequential, se predice cada pedido antes de aprender de él. (0,75 puntos)

## Ejercicio 3. Ciclo MAPE-K (4 puntos)

La empresa quiere que el sistema se ajuste solo cuando cambie el comportamiento de las demoras. Tiene disponibles el detector ADWIN, un registro de modelos y Optuna para buscar hiperparámetros.

a) Describí qué hace cada etapa del ciclo (monitorear, analizar, planificar y ejecutar) en este caso, y qué guarda la base de conocimiento. (2,5 puntos)

b) Definí el criterio para publicar un modelo nuevo. Tiene que estar fijado de antemano y ser verificable. (0,75 puntos)

c) Proponé dos controles que eviten que el ajuste automático empeore el sistema. (0,75 puntos)
