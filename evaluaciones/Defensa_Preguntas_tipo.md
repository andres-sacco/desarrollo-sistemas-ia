# Desarrollo de sistemas de IA: preguntas tipo de la defensa oral

Esta guía es para los estudiantes. En la defensa de la entrega 5, después de la exposición de 15 minutos, cada integrante responde preguntas individuales sobre cualquier parte del sistema, aunque no la haya programado. Las preguntas reales se adaptan a cada trabajo, pero se parecen a estas.

## Qué se evalúa

El criterio "Respuestas individuales" vale 2 de los 3 puntos de la defensa. Una buena respuesta:

- **Justifica con números del propio trabajo**: "elegimos 0,18 porque la matriz de costos da ese umbral", y no "porque funcionaba mejor".
- **Muestra dónde está en el código** o en el informe, si se le pide.
- **Reconoce los límites**: decir "no lo probamos, y lo haríamos así" vale más que inventar una respuesta.
- **Es coherente con lo entregado**: si el informe dice una cosa y la respuesta otra, se nota.

Si un integrante no puede explicar partes centrales del sistema, su entrega 5 queda desaprobada y defiende de nuevo en la semana 16.

## Preguntas por unidad

### Unidad 1. Diseño

1. ¿Qué decisión automatiza el sistema y quién la tomaba antes? ¿Cuánto cuesta un error de cada tipo?
2. ¿Por qué hace falta IA? ¿Qué resultado da una regla simple o el modelo de referencia?
3. ¿Qué métrica de negocio mueve su modelo y cómo saben que la mueve?
4. Muestren el diagrama C4 de contenedores: ¿qué pasa si se cae cada contenedor?

### Unidad 2. Conocimiento

5. ¿Qué aporta el componente de conocimiento que el modelo solo no resuelve? Muestren un caso concreto.
6. ¿Cómo verificaron la base de reglas? ¿Encontraron alguna redundancia, contradicción o hueco?
7. Si usan una red bayesiana, ¿de dónde salen sus tablas? ¿Qué independencias supone?
8. Si usan un RAG, ¿qué guardrail tiene y qué pasa si el LLM inventa algo?

### Unidad 3. Aprendizaje

9. ¿Cómo saben que no hay fuga de datos? Recorran el pipeline y digan dónde se ajusta cada transformación.
10. ¿Por qué eligieron esa partición: aleatoria, estratificada o temporal?
11. ¿Por qué eligieron ese modelo y no el segundo mejor? ¿La diferencia supera la variación entre particiones?
12. Si mañana les dan el doble de datos, ¿qué esperan que pase con cada modelo?

### Unidad 4. Producción

13. Muestren una predicción de punta a punta: el pedido, la validación, el modelo, la respuesta y el registro.
14. ¿Qué versión del modelo está sirviendo y con qué datos y qué código se entrenó?
15. ¿Qué prueba falla si alguien rompe el contrato de la API? Muéstrenla en el CI.
16. ¿Cuánto cuesta una predicción y qué parte del costo pesa más?

### Unidad 5. Decisión

17. ¿Cómo calcularon el umbral? Si el costo de un falso negativo se duplica, ¿cómo cambia?
18. ¿Cuántos casos por día van a una persona? ¿Alcanza la gente para revisarlos?
19. Elijan una decisión del registro y explíquenla con sus valores SHAP.

### Unidad 6. Evaluación

20. ¿Qué intervalo de confianza tiene su métrica principal y cómo lo calcularon?
21. ¿Su modelo está calibrado? ¿Cómo lo saben y por qué importa para el umbral?
22. ¿Qué grupos compararon en el análisis de equidad, con qué criterio y qué encontraron?
23. En su plan A/B, ¿cuántos casos necesitan, cuánto dura y qué los haría no lanzar el cambio?

### Unidad 7. Adaptación

24. ¿Qué deriva simularon y cuánto tardó el detector en verla? ¿Por qué eligieron esos parámetros?
25. Recorran el ciclo MAPE-K: ¿qué hace cada etapa y qué guarda la base de conocimiento?
26. ¿Qué impide que el ciclo publique un modelo peor que el actual?
27. ¿Qué parte del sistema no se adapta sola y debería revisar una persona?

## Preguntas de cierre

28. ¿Cuál es el mayor riesgo del sistema si se usara de verdad mañana?
29. ¿Qué harían distinto si empezaran de nuevo?
30. ¿Para qué usaron asistentes de IA y cómo verificaron lo que produjeron?
