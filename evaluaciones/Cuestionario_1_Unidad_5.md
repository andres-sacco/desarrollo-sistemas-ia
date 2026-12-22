# Desarrollo de sistemas de IA: cuestionario 1, unidad 5

*Cuestionario de práctica para el parcial 2 (semana 14). No lleva nota. Se publica después de la clase de la semana 9, que cierra la unidad 5.*

**Caso: inspección de pérdidas en una red de agua**

Nombre y apellido: ______________________________  Legajo: ____________  Fecha: ____________

## Instrucciones

- Duración: 30 minutos. Resolvelo solo, en papel y con reloj, como si fuera el parcial.
- Podés usar tu hoja de fórmulas del parcial. No se permiten otros materiales ni dispositivos.
- Mostrá los pasos de cada cálculo. Redondeá los resultados a tres decimales.
- Puntaje total: 10 puntos. Con 6 o más, estás en condiciones de aprobar esta parte del parcial 2.

## Contexto del caso

Una distribuidora de agua recibe unos 2.000 avisos de posibles pérdidas por día, entre llamados de vecinos y alarmas de sensores de presión. Un modelo estima, para cada aviso, la probabilidad calibrada p de que haya una pérdida real. Con esa probabilidad, el sistema decide si manda una cuadrilla.

Mandar una cuadrilla a un aviso sin pérdida cuesta $40.000. No mandarla cuando hay una pérdida cuesta en promedio $160.000 en agua perdida y daños. Tomá como costo cero los aciertos.

## Ejercicio 1. Umbral por costos (4 puntos)

a) Escribí el costo esperado de mandar la cuadrilla y el de no mandarla en función de p. Calculá el umbral de probabilidad a partir del cual conviene mandarla. (2 puntos)

b) Para tres avisos con p = 0,10, p = 0,25 y p = 0,60, calculá el costo esperado de cada acción e indicá qué decide el sistema. (1,5 puntos)

c) Explicá por qué este umbral solo es válido si las probabilidades del modelo están calibradas, y qué harías si no lo estuvieran. (0,5 puntos)

## Ejercicio 2. Humano en el circuito (3 puntos)

La distribuidora propone esta política: el sistema manda la cuadrilla solo si p ≥ 0,60, descarta el aviso solo si p < 0,10, y un operador revisa los avisos que quedan en el medio. En un día típico, los avisos se distribuyen así:

| Probabilidad | Avisos por día |
| --- | --- |
| p < 0,10 | 1.100 |
| 0,10 ≤ p < 0,20 | 400 |
| 0,20 ≤ p < 0,60 | 350 |
| p ≥ 0,60 | 150 |

a) ¿Cuántos avisos por día revisa una persona? Si un operador revisa 25 avisos por hora, ¿cuántas horas de operador por día hacen falta? (1 punto)

b) La empresa tiene solo dos operadores de 8 horas. Proponé una franja de revisión que entre en esa capacidad y justificala con el umbral del ejercicio 1. (1,5 puntos)

c) Nombrá un riesgo de la revisión humana y un control para reducirlo. (0,5 puntos)

## Ejercicio 3. Decisión secuencial y explicación (3 puntos)

a) Un agente aprende con Q-learning en qué orden atender los avisos. Tiene Q(s, a) = 2,0. Al tomar la acción a en el estado s recibe una recompensa r = −1 y pasa a un estado s' con max Q(s', a') = 3,0. Con α = 0,5 y γ = 0,9, calculá el nuevo valor de Q(s, a). (1,5 puntos)

b) Para un aviso, SHAP da un valor base de −2,0 en log-odds y estos aportes: `caida_de_presion` +1,2; `reclamos_de_vecinos` +0,5; `antiguedad_del_cano` −0,3. Calculá la predicción en log-odds y en probabilidad. Según el umbral del ejercicio 1, ¿se manda la cuadrilla? (1 punto)

c) Indicá cuatro datos que tiene que guardar el registro de cada decisión para poder auditarla después. (0,5 puntos)
