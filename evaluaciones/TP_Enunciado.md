# Desarrollo de sistemas de IA: trabajo práctico integrador

## Objetivo

A lo largo de la cursada, cada grupo construye un sistema de IA completo sobre un dominio que elige. El sistema:

1. combina un componente de **conocimiento explícito** (reglas, ontología o red bayesiana) con un **modelo de aprendizaje automático**;
2. se **despliega como servicio** versionado, probado y monitoreado;
3. **decide de forma automatizada** con límites de riesgo, supervisión humana y registro de cada decisión;
4. se **evalúa** con métricas y experimentos que sostienen sus conclusiones;
5. **se adapta** a los cambios en los datos con un ciclo de control.

Es el mismo recorrido que hacemos en clase con Conecta, el caso del curso, pero sobre un problema propio.

## Condiciones

- **Grupos** de 2 o 3 personas. Los grupos se informan al docente antes de la semana 3.
- **Dominio** a elección, aprobado por el docente en la entrega 1. Debe cumplir estas condiciones:
  - Hay una decisión que se repite muchas veces y que hoy toma una persona o una regla fija.
  - Hay datos disponibles y de uso permitido, con al menos 2.000 registros etiquetados, o la forma de construirlos. Fuentes sugeridas: datos.gob.ar, Kaggle, el repositorio UCI o datos sintéticos generados con un procedimiento documentado.
  - Existe conocimiento del dominio que se pueda expresar como reglas, relaciones o probabilidades: normativa, protocolos, criterios de expertos.
  - Los errores tienen costos distintos que se puedan estimar.
- **Repositorio Git** único por grupo, compartido con el docente desde la entrega 1. Deben figurar los commits de todos los integrantes. La contribución individual se revisa en el historial y en la defensa; la rúbrica dice qué pasa si un integrante no tiene aportes en una entrega.
- **Lenguaje y herramientas**: Python, scikit-learn, MLflow, FastAPI, Docker y Git. Se pueden sumar otras librerías si se justifican en un ADR (registro de decisión de arquitectura).
- **Uso de asistentes de IA**: está permitido para escribir código y revisar textos. Cada integrante debe poder explicar y modificar cualquier parte del sistema en la defensa. El README incluye una sección breve que indica para qué se usaron.
- **Datos personales**: si el dominio usa datos de personas, se anonimizan o se usan datos públicos o sintéticos, y se analiza el cumplimiento de la Ley 25.326.

Ejemplos de dominios aceptables: triage de consultas en una mesa de ayuda universitaria; priorización de inspecciones de seguridad alimentaria; detección de transacciones anómalas en una cooperativa; recomendación de rutas de reparto; clasificación de denuncias ciudadanas a un municipio; predicción de deserción en un curso en línea. No se aceptan los casos de los parciales ni el caso Conecta.

## Estructura del repositorio

```
README.md          cómo instalar, entrenar, levantar el servicio y reproducir resultados
docs/              informes de cada entrega, diagramas C4 y ADR
data/              instrucciones para obtener los datos (los datos se versionan con DVC)
src/
  conocimiento/    reglas, ontología o red bayesiana
  datos/           carga, validación y pipeline de preparación
  modelos/         entrenamiento y evaluación
  servicio/        API FastAPI y contratos Pydantic
  decision/        motor de decisión
  adaptacion/      monitoreo, detección de deriva y ciclo MAPE-K
tests/             pruebas automáticas
Dockerfile
.github/workflows/ integración continua
```

La estructura es una sugerencia: se puede cambiar si se explica en el README.

## Entregas

Cada entrega se apoya en la anterior y se identifica con una etiqueta de Git (`entrega-1`, `entrega-2`, etc.) que se sube antes de las 23:59 del día anterior a la clase de la semana indicada. Cada entrega vence después de la clase que enseña lo último que pide.

### Entrega 1. Propuesta y diseño (semana 3, 10 % del TP)

Unidad 1. Se entrega en `docs/entrega1.pdf` (de 4 a 6 páginas):

1. **Problema**: qué decisión se automatiza o se asiste, quién la toma hoy, cuántas veces y con qué costo.
2. **Por qué IA**: qué aporta frente a una regla fija o a un proceso manual.
3. **Requisitos** funcionales y no funcionales medibles: latencia, costo, privacidad, explicabilidad.
4. **Métricas**: al menos dos de negocio y dos técnicas, con el valor que se considerará un éxito.
5. **Datos**: fuente, licencia, volumen, variables, etiqueta, calidad esperada y cómo se dividirán.
6. **Arquitectura**: diagramas C4 de contexto y de contenedores, y al menos un ADR.
7. **Riesgos éticos y legales**: sesgos posibles, datos personales y nivel de riesgo según el AI Act europeo como referencia.
8. **Plan de trabajo**: quién hace qué en cada entrega.

El repositorio debe existir, con la estructura inicial y un README.

### Entrega 2. Conocimiento y modelo base (semana 6, 20 % del TP)

Unidades 2 y 3.

1. **Componente de conocimiento**: una base de reglas con motor de inferencia (al menos 10 reglas, con explicación de la traza), una ontología o grafo de conocimiento consultable, o una red bayesiana con sus tablas justificadas. Debe aportar algo que el modelo solo no resuelve: restricciones duras, casos sin datos, explicación o normativa. Si es una base de reglas, el informe incluye la verificación de anomalías: redundancias, subsunciones, contradicciones, ciclos, reglas muertas y huecos de cobertura.
2. **Pipeline de datos** con `Pipeline` de scikit-learn o equivalente, sin fuga de datos, con la partición elegida justificada (aleatoria, estratificada o temporal).
3. **Modelo de referencia** simple (por ejemplo, la clase mayoritaria o una regla) y **al menos tres modelos candidatos** comparados con validación cruzada.
4. **Experimentos registrados en MLflow**: parámetros, métricas y artefactos de cada corrida, y el mejor modelo en el registro de modelos.
5. **Informe corto** en `docs/entrega2.md` (2 a 4 páginas): cómo se integra el conocimiento con el modelo, tabla de resultados, modelo elegido y por qué.

### Entrega 3. Servicio en producción (semana 8, 20 % del TP)

Unidad 4.

1. **API FastAPI** que sirve el modelo registrado y el componente de conocimiento, con contratos de entrada y salida en Pydantic, respuestas de error y un endpoint de salud.
2. **Contenedor Docker** que levanta el servicio con un solo comando.
3. **Pruebas automáticas** con pytest: al menos pruebas del pipeline de datos, del contrato de la API y una prueba de desempeño mínimo del modelo.
4. **Integración continua**: un workflow que corre las pruebas en cada push.
5. **Versionado** de datos con DVC (u otra herramienta justificada) y del modelo en el registro de MLflow; la API informa qué versión responde.
6. **Observabilidad**: logs estructurados de cada predicción y métricas del servicio (latencia, errores, cantidad de pedidos).
7. **Informe** en `docs/entrega3.md`: patrón de despliegue elegido, diagrama C4 actualizado y estimación del costo por predicción.

### Entrega 4. Decisión y evaluación (semana 12, 20 % del TP)

Unidades 5 y 6.

1. **Motor de decisión** que combina el modelo y las reglas: umbrales calculados a partir de la matriz de costos de los errores, con el cálculo documentado.
2. **Humano en el circuito**: una franja de casos dudosos que se escala a una persona, con el criterio y el volumen esperado.
3. **Registro de decisiones**: cada decisión se guarda con su entrada, la versión del modelo, el resultado, las reglas activadas y la explicación SHAP de las variables principales.
4. **Evaluación completa** en `docs/entrega4.md`:
   - métricas adecuadas al problema con intervalos de confianza;
   - curvas (ROC o PR) y calibración, con calibración aplicada si hace falta;
   - análisis de equidad entre al menos dos grupos, con una métrica justificada (paridad demográfica o igualdad de oportunidades);
   - pruebas de robustez frente a datos faltantes o perturbados;
   - si el sistema usa un LLM o un RAG, su evaluación de fidelidad y relevancia;
   - un **plan de prueba A/B**: hipótesis, métrica primaria, tamaño de muestra, duración y criterio de decisión.

### Entrega 5. Adaptación y cierre (semana 13, 30 % del TP)

Unidad 7 y todas las anteriores.

1. **Datos con deriva simulada**: un procedimiento documentado que genera al menos un cambio abrupto y uno gradual.
2. **Detección de deriva** con al menos un detector (ADWIN, DDM, Page-Hinkley, PSI o prueba KS), con sus parámetros justificados.
3. **Ciclo MAPE-K**: monitorear, analizar, planificar y ejecutar sobre una base de conocimiento con el historial y los umbrales. La acción puede ser reentrenar, ajustar umbrales o cambiar de modelo; el nuevo modelo se promueve solo si supera al actual en una evaluación definida de antemano.
4. **Informe final** en `docs/informe_final.pdf` (10 a 15 páginas): el sistema completo, las decisiones de diseño, los resultados, los límites, los riesgos y el trabajo futuro.
5. **Demostración y defensa oral** de 15 minutos más preguntas: todos los integrantes exponen, y cada uno responde preguntas individuales sobre cualquier parte del sistema.

## Evaluación

La rúbrica completa está en `TP_Rubrica.md`. Criterios comunes a todas las entregas:

- **Funcionamiento**: el sistema corre desde cero siguiendo el README y reproduce los resultados informados.
- **Calidad técnica**: decisiones de diseño justificadas, código claro y probado, sin fuga de datos.
- **Evaluación**: las conclusiones se sostienen con métricas y experimentos bien diseñados.
- **Responsabilidad**: se analizan sesgos, riesgos y límites del sistema.
- **Comunicación**: informes claros y una defensa individual coherente con lo entregado.

Reglas de corrección:

- Cada entrega se devuelve con correcciones en los 7 días siguientes. La entrega 5 se califica al terminar la defensa de la semana 13.
- Una entrega no aprobada (menos de 4) puede reentregarse una vez, con un tope del 80 % del puntaje de esa entrega.
- Una entrega fuera de término pierde un punto por día de demora, hasta tres días; después se considera no entregada.
- La nota del TP es el promedio ponderado de las cinco entregas. Para aprobar el TP hace falta un promedio de 4 o más y la entrega 5 aprobada.
- La nota de la entrega 5 puede ser individual: si un integrante no puede explicar partes del sistema en la defensa, su nota en esa entrega se ajusta.
- Si la entrega 5 no se aprueba, el grupo (o el integrante, si la nota es individual) la reentrega y la defiende de nuevo en la semana 16, antes del cierre de actas, con un tope del 80 % del puntaje.
