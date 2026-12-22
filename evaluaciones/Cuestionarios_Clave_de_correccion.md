# Desarrollo de sistemas de IA: clave de corrección de los cuestionarios

Documento para el equipo docente. Los cuestionarios son de práctica para el parcial 2 y no llevan nota: la resolución se publica después, para que los estudiantes se autocorrijan.

| Cuestionario | Unidad | Se publica después de la clase de la semana | Resolución |
| --- | --- | --- | --- |
| 1. Inspección de pérdidas | 5 | 9 | Con la clase de la semana 11 |
| 2. Reseñas falsas | 6 | 11 | Con la clase de la semana 12 |
| 3. Delivery | 7 | 12 | Con la clase de la semana 13 |
| Integrador (colectivos) | 5 a 7 | 13 | Tres días antes del parcial 2 |

## Criterios generales

- Cada cuestionario vale 10 puntos. Con 6 o más, el estudiante está en condiciones de aprobar esa parte del parcial 2, que aprueba con 60 de 100.
- En los cálculos, un error aritmético con el planteo correcto pierde como máximo la mitad del puntaje del ítem. Un resultado sin desarrollo recibe como máximo la mitad.
- Un error arrastrado de un ítem anterior no se penaliza de nuevo si el planteo del ítem siguiente es correcto.
- En los ítems de criterio, una respuesta distinta de la sugerida recibe el puntaje completo si está bien justificada con los datos del caso.

## Cuestionario 1: unidad 5 (inspección de pérdidas)

### Ejercicio 1 (4 puntos)

- a) Costo esperado de mandar: (1 − p) × 40.000. Costo esperado de no mandar: p × 160.000. Conviene mandar cuando (1 − p) × 40.000 < p × 160.000, es decir, p > 40.000 / (40.000 + 160.000) = **0,200**. (2 puntos: 1 por las dos expresiones y 1 por el umbral)
- b) (0,5 puntos por aviso)

| p | Mandar | No mandar | Decisión |
| --- | --- | --- | --- |
| 0,10 | 36.000 | 16.000 | No mandar |
| 0,25 | 30.000 | 40.000 | Mandar |
| 0,60 | 16.000 | 96.000 | Mandar |

- c) El cálculo usa p como la frecuencia real de pérdidas entre los avisos con ese puntaje. Si el modelo está mal calibrado, el umbral teórico no minimiza el costo. Se calibra con `CalibratedClassifierCV` (Platt o isotónica) y se verifica con una curva de calibración o con el puntaje de Brier, o se elige el umbral empírico que minimiza el costo en validación. (0,5 puntos)

### Ejercicio 2 (3 puntos)

- a) 400 + 350 = **750 avisos por día**; 750 / 25 = **30 horas de operador**, unos 4 operadores de 8 horas. (1 punto)
- b) Dos operadores dan 16 horas, es decir, 400 avisos. Los avisos con 0,10 ≤ p < 0,20 están por debajo del umbral de costo, así que descartarlos en forma automática es la decisión de menor costo esperado. Se revisa solo la franja 0,20 ≤ p < 0,60 (350 avisos), y la capacidad que sobra (unos 50 avisos) se usa para auditar una muestra al azar de las decisiones automáticas. (1,5 puntos: 0,5 por una franja que entra en la capacidad, 0,5 por justificarla con el umbral y 0,5 por un uso sensato del resto) Se acepta también subir el límite superior (por ejemplo, revisar entre 0,20 y 0,45) si se justifica con el costo.
- c) Sesgo de automatización: el operador acepta la sugerencia del sistema sin revisarla. Controles: no mostrar la sugerencia antes de que el operador opine, medir la tasa de coincidencia, auditar una muestra de las revisiones o rotar los casos. También vale la fatiga por volumen, con un tope de casos por turno. (0,5 puntos)

### Ejercicio 3 (3 puntos)

- a) Q(s, a) ← Q(s, a) + α [r + γ max Q(s', a') − Q(s, a)] = 2,0 + 0,5 × (−1 + 0,9 × 3,0 − 2,0) = 2,0 + 0,5 × (−0,3) = **1,850**. (1,5 puntos: 0,75 por la fórmula y 0,75 por el resultado)
- b) Log-odds: −2,0 + 1,2 + 0,5 − 0,3 = **−0,600**. Probabilidad: 1 / (1 + e^0,6) = **0,354**. Como 0,354 > 0,200, **se manda la cuadrilla**. La variable que más empuja hacia la pérdida es la caída de presión. (1 punto)
- c) Cuatro de estos datos: identificador y fecha, entrada usada, versión del modelo, probabilidad, umbral vigente, reglas activadas, decisión tomada, explicación (aportes SHAP principales), si intervino una persona y quién, y el resultado real cuando se conoce. (0,5 puntos)

## Cuestionario 2: unidad 6 (reseñas falsas)

### Ejercicio 1 (4 puntos)

- a) VP = 70, FP = 50, FN = 30, VN = 850. (1 punto)
- b) Precisión = 70 / 120 = **0,583**; exhaustividad = 70 / 100 = **0,700**; F1 = 2 × 70 / (2 × 70 + 50 + 30) = **0,636**; exactitud = (70 + 850) / 1.000 = **0,920**. (0,5 puntos cada una)
- c) Un modelo que nunca marca tiene exactitud 900 / 1.000 = **0,900**, casi lo mismo que el modelo, sin detectar ninguna reseña falsa. Para comparar antes de elegir el umbral conviene la PR-AUC (precisión promedio): resume todos los umbrales y se concentra en la clase positiva, que es la minoritaria. La ROC-AUC es aceptable si se aclara que, con clases desbalanceadas, puede dar una imagen optimista. (1 punto)

### Ejercicio 2 (3 puntos)

- a) (0,5 puntos por tasa, con los dos grupos)

| Grupo | Tasa de selección | Tasa de verdaderos positivos | Tasa de falsos positivos |
| --- | --- | --- | --- |
| Nuevo | 50 / 200 = 0,250 | 30 / 40 = 0,750 | 20 / 160 = 0,125 |
| Antiguo | 70 / 800 = 0,088 | 40 / 60 = 0,667 | 30 / 740 = 0,041 |

- b) No hay paridad demográfica (0,250 frente a 0,088). La igualdad de oportunidades se cumple en forma aproximada: hay 0,083 de diferencia en la tasa de verdaderos positivos. Como las tasas base son distintas (0,200 frente a 0,075), exigir paridad demográfica obligaría a marcar reseñas legítimas o a dejar pasar falsas, así que la igualdad de oportunidades es el criterio más adecuado. Lo que preocupa es que la tasa de falsos positivos de los vendedores nuevos es tres veces la de los antiguos: se les ocultan más reseñas legítimas, y eso les hace perder ventas justo cuando están empezando. Medidas válidas: revisión humana antes de ocultar las reseñas de vendedores nuevos, vigilar también la igualdad de probabilidades (equalized odds), revisar variables que actúan como sustituto de la antigüedad o ajustar el umbral con el costo de cada error. (1,5 puntos: 0,5 por el diagnóstico de los dos criterios, 0,5 por elegir y justificar, 0,5 por la tasa de falsos positivos y la medida)

### Ejercicio 3 (3 puntos)

- a) n = 7,84 × (0,10 × 0,90 + 0,08 × 0,92) / 0,02² = 7,84 × 0,1636 / 0,0004 = **3.207 compradores por grupo** (se redondea hacia arriba). Con 400 por día alcanza en 3.207 / 400 = 8,02, es decir, **9 días**. Conviene correr **2 semanas completas** para cubrir el ciclo semanal de compras, más el tiempo necesario para observar si hubo un reclamo después de cada compra. (1,5 puntos: 0,75 por n y 0,75 por la duración justificada)
- b) No se corta. Mirar los resultados antes de tiempo y detenerse en cuanto aparece un valor p bajo infla la tasa de falsos positivos: con muchas miradas, alguna da significativa por azar. Antes de empezar se fija la métrica primaria, el tamaño de muestra, la duración y el criterio, por ejemplo: se lanza si la baja de la tasa de reclamos es significativa con α = 0,05 al terminar las 2 semanas y ninguna métrica de resguardo empeora. Métricas de resguardo: ventas o conversión, cantidad de reseñas visibles, quejas de vendedores. (1,5 puntos: 0,75 por explicar el problema de mirar antes, 0,5 por el criterio y 0,25 por la métrica de resguardo)

## Cuestionario 3: unidad 7 (delivery)

### Ejercicio 1 (3 puntos)

- a) **Abrupta, de concepto**: cambia de un día para otro la relación entre las variables (distancia, hora) y la demora. (1 punto)
- b) **Gradual (o incremental), de datos**: cambia la distribución de una variable, la zona de origen, pero no la relación con la demora. Puede no hacer falta reentrenar si el modelo ya vio pedidos de esas zonas. (1 punto)
- c) **Recurrente, de concepto**: el patrón de las fiestas aparece y desaparece cada año. Conviene guardar el modelo o la corrección de ese período y volver a usarlos, en lugar de reaprenderlos cada vez. (1 punto)

En cada ítem: 0,5 por el tipo y 0,5 por datos o concepto con la justificación.

### Ejercicio 2 (3 puntos)

- a) ln(10⁷) = 16,118. Con n = 2.000, ε = √(16,118 / 4.000) = **0,063**. Como ΔG = 0,05 < ε, **la hoja no se divide todavía**. Hace falta que ε < 0,05, es decir, n > 16,118 / (2 × 0,05²) = 3.223,6, así que **3.224 ejemplos**. (1,5 puntos: 0,75 por ε y la decisión, 0,75 por el mínimo)
- b) Con un δ más bajo, ADWIN exige más evidencia para cortar la ventana: da menos falsas alarmas, pero detecta los cambios reales más tarde. (0,75 puntos)
- c) Si el modelo aprendiera el pedido antes de predecirlo, se evaluaría con un dato que ya vio y la métrica sería optimista. Prediciendo primero, cada pedido funciona como un dato de prueba nuevo y después como un dato de entrenamiento, igual que en producción. (0,75 puntos)

### Ejercicio 3 (4 puntos)

- a) (2,5 puntos: 0,5 por cada etapa y 0,5 por la base de conocimiento)
  - **Monitorear**: registrar cada predicción y, cuando se conoce la hora real, su error. Calcular métricas por ventana (exactitud, exhaustividad de los pedidos tarde) y pasar el error al detector ADWIN.
  - **Analizar**: decidir si hay un síntoma, porque ADWIN detecta un cambio o una métrica cae por debajo del umbral fijado. Distinguir deriva de datos y de concepto, y descartar fallas de datos (por ejemplo, nulos o un campo que dejó de llegar).
  - **Planificar**: elegir la acción. Puede ser mantener, ajustar el umbral, reiniciar el modelo online o buscar un candidato con Optuna sobre los datos recientes.
  - **Ejecutar**: entrenar el candidato, evaluarlo con el criterio fijado, registrarlo y publicarlo (o descartarlo), con la posibilidad de volver atrás.
  - **Base de conocimiento**: umbrales y parámetros del detector, historial de métricas y de alarmas, versiones de modelos y sus resultados, acciones tomadas y quién las aprobó, y modelos guardados para derivas recurrentes.
- b) Ejemplo: el candidato se publica si, en una ventana de pedidos posteriores a la detección que no se usó para entrenarlo, supera al modelo actual en la exhaustividad de los pedidos tarde por al menos 0,02 sin bajar la precisión más de 0,01. Tiene que ser una comparación sobre datos que ninguno de los dos modelos vio. (0,75 puntos)
- c) Dos de estos controles: tope de reentrenamientos por semana; aprobación humana si el cambio supera cierto tamaño; despliegue en sombra o canary antes de publicar; vuelta atrás automática si la métrica empeora; alerta a una persona en cada publicación; registro auditable de cada acción. (0,75 puntos)

## Cuestionario integrador (colectivos)

### Ejercicio 1 (3,5 puntos)

- a) Umbral = 300.000 / (300.000 + 1.200.000) = **0,200**. (1 punto)
- b) p = 0,15: mandar cuesta 0,85 × 300.000 = 255.000 y no mandar, 0,15 × 1.200.000 = 180.000, así que **no se manda**. p = 0,40: mandar cuesta 180.000 y no mandar, 480.000, así que **se manda**. (0,5 puntos por unidad)
- c) Una franja alrededor del umbral, por ejemplo 0,15 ≤ p < 0,30, donde la diferencia de costo esperado entre las dos acciones es chica y el criterio del jefe de taller (kilometraje, último service, rutas exigentes) puede cambiar la decisión. El ancho se fija con la capacidad del taller y la cantidad de unidades que caen en la franja. Se registra la entrada, la probabilidad, la versión del modelo, el umbral, la decisión, si la tomó una persona y quién, el motivo y el resultado real. (1,5 puntos: 0,5 por la franja, 0,5 por el criterio y 0,5 por el registro)

### Ejercicio 2 (3,5 puntos)

- a) VP = 40, FP = 40, FN = 10, VN = 410. Precisión = **0,500**; exhaustividad = **0,800**; F1 = 80 / 130 = **0,615**; exactitud = 450 / 500 = **0,900**. (2 puntos: 0,4 por la matriz y 0,4 por cada métrica)
- b) El puntaje de Brier es el error cuadrático medio entre la probabilidad predicha y el resultado (0 o 1); cuanto más bajo, mejor, y combina calibración y discriminación. El umbral de 0,200 compara costos esperados calculados con p: si el modelo dice 0,3 pero esas unidades fallan el 10 % de las veces, se mandan al taller unidades de más. Se calibra con `CalibratedClassifierCV` (Platt o isotónica) sobre datos que no se usaron para entrenar, y se verifica con la curva de calibración. (1,5 puntos)

### Ejercicio 3 (3 puntos)

- a) **Gradual**, y **de datos y de concepto**: cambia la composición de la flota (datos) y, para los eléctricos, la relación entre las variables y la falla (concepto). Conviene agregar el tipo de motor como variable o tener modelos separados. (1 punto)
- b) Monitorear: métricas por mes y por tipo de motor, y proporción de eléctricos. Analizar: síntoma si la exhaustividad de los eléctricos cae por debajo de un umbral o si un detector marca un cambio. Planificar: reentrenar con el tipo de motor, o entrenar un modelo para eléctricos. Ejecutar: evaluar el candidato y publicarlo solo si supera al actual. Base de conocimiento: umbrales, historial de métricas, versiones y decisiones. Criterio de publicación: supera al actual en un mes de validación posterior que no se usó para entrenarlo, por un margen fijado de antemano, sin empeorar en los diésel. (2 puntos: 1,25 por las etapas y la base de conocimiento, 0,75 por el criterio)
