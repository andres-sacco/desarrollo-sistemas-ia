ARCHIVO = "DSIA_S08_Despliegue_y_modelos_como_servicio"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Arquitecturas de despliegue y modelos como servicio",
     "notas": "Empezamos la unidad 4, integración en entornos productivos. Ayer venció la Entrega 2: la devolución llega en siete días. Hasta ahora el modelo de prioridad de Conecta vive en un script y en MLflow; nadie lo puede usar. Hoy vemos cómo elegir un patrón de despliegue, cómo exponer el modelo como una API con un contrato claro y cómo empaquetarlo en un contenedor. En el laboratorio armamos la API con FastAPI y la corremos en Docker."},

    {"tipo": "pasos", "titulo": "Del modelo al servicio",
     "subtitulo": "El recorrido de la clase de hoy",
     "pasos": [
         {"titulo": "Patrón", "texto": "Lote, tiempo real, streaming o edge"},
         {"titulo": "Serializar", "texto": "Guardar el pipeline entrenado"},
         {"titulo": "Contrato", "texto": "Entradas y salidas validadas"},
         {"titulo": "API", "texto": "Un endpoint /predict con FastAPI"},
         {"titulo": "Contenedor", "texto": "Docker y, a escala, Kubernetes"},
     ],
     "nota": "Al final de la clase, el modelo de Conecta responde pedidos HTTP desde un contenedor.",
     "imagen": "salto",
     "alto": 1.3,
     "notas": "Este es el recorrido. Primero decidimos cuándo y cómo se necesitan las predicciones, porque eso define toda la arquitectura. Después guardamos el pipeline entrenado en un archivo, definimos qué recibe y qué devuelve el servicio, lo exponemos como API y lo empaquetamos en un contenedor que corre igual en cualquier máquina. Kubernetes lo vemos a nivel conceptual."},

    {"tipo": "tabla", "titulo": "Cuatro patrones de despliegue",
     "subtitulo": "Se eligen según cuándo hace falta la predicción",
     "encabezados": ["Patrón", "Cómo funciona", "Latencia", "En Conecta"],
     "anchos": [2.2, 4.0, 1.8, 3.9],
     "filas": [
         ["Lote", "Predice muchos registros cada cierto tiempo", "Horas",
          "Riesgo de reclamo de cada cliente, cada noche"],
         ["Tiempo real", "Responde cada pedido por una API", "Milisegundos",
          "Prioridad de cada reclamo al entrar"],
         ["Streaming", "Consume eventos de una cola continua", "Segundos",
          "Detectar una ola de reclamos en una zona"],
         ["Edge", "Corre en el dispositivo, sin servidor", "Milisegundos, sin red",
          "Diagnóstico dentro del router del cliente"],
     ],
     "notas": "En lote, un proceso programado toma muchos registros, predice y guarda los resultados en una tabla; es el patrón más simple y barato. En tiempo real, el modelo está detrás de una API y responde cada pedido: es lo que necesita la prioridad de un reclamo que acaba de entrar. En streaming, el modelo consume eventos de una cola como Kafka, por ejemplo las alarmas de la red y los reclamos, y detecta patrones en segundos. En edge, el modelo corre en el dispositivo: un router que diagnostica su propia conexión sin depender de la red."},

    {"tipo": "cajas", "titulo": "¿Cómo elegir el patrón?",
     "subtitulo": "Latencia, costo y complejidad se mueven juntos",
     "cajas": [
         {"titulo": "Preguntas", "items": ["¿Cuándo se usa la predicción?",
                                          "¿Los datos existen antes del pedido?",
                                          "¿Cuánto cuesta responder tarde?"]},
         {"titulo": "Compromisos", "items": ["Lote: barato y simple, pero viejo",
                                            "Tiempo real: exige disponibilidad",
                                            "Streaming y edge: más infraestructura"]},
     ],
     "imagen": "caminos",
     "notas": "La primera pregunta es cuándo se usa la predicción: si el operador la necesita en el momento en que entra el reclamo, el lote no sirve. La segunda es si las entradas existen antes: si se pueden calcular de noche, conviene precalcular. La tercera es el costo de llegar tarde. Cuanto menor la latencia, más caro y complejo es el sistema: un servicio en tiempo real tiene que estar disponible todo el día, escalar en los picos y monitorearse. Es el ejercicio 4 del parcial: elegir y justificar."},

    {"tipo": "diagrama", "titulo": "Conecta combina patrones",
     "subtitulo": "Lote para lo pesado, tiempo real para lo urgente",
     "nodos": [
         {"id": "cl", "texto": "App o web del cliente", "x": 0.7, "y": 2.1, "w": 2.3, "h": 1.0, "estilo": "celeste"},
         {"id": "api", "texto": "API de prioridad /predict", "x": 3.7, "y": 2.1, "w": 2.6, "h": 1.0},
         {"id": "md", "texto": "Motor de decisión", "x": 7.0, "y": 2.1, "w": 2.5, "h": 1.0, "estilo": "negro"},
         {"id": "op", "texto": "Cola de atención u operador", "x": 10.2, "y": 2.1, "w": 2.45, "h": 1.0, "estilo": "oscuro"},
         {"id": "lt", "texto": "Lote: corre cada noche", "x": 0.7, "y": 4.6, "w": 2.3, "h": 1.0, "estilo": "nota"},
         {"id": "vp", "texto": "Variables precalculadas por cliente", "x": 3.7, "y": 4.6, "w": 2.6, "h": 1.0, "estilo": "negro"},
         {"id": "job", "texto": "Proceso nocturno", "x": 7.0, "y": 4.6, "w": 2.5, "h": 1.0},
         {"id": "db", "texto": "Historial de clientes y red", "x": 10.2, "y": 4.6, "w": 2.45, "h": 1.0, "estilo": "celeste"},
     ],
     "flechas": [["cl", "api", "reclamo"], ["api", "md", "prioridad"], ["md", "op"],
                 ["db", "job"], ["job", "vp"], ["vp", "api", "lectura rápida"]],
     "nota": "La API solo calcula en el momento lo que cambia con cada reclamo.",
     "notas": "Arriba, el camino en tiempo real: el cliente carga el reclamo, la API predice la prioridad y el motor de decisión lo deriva a la cola correspondiente o a una persona. Abajo, un proceso en lote corre cada noche sobre el historial y deja precalculadas variables como los reclamos de los últimos 30 días o el estado de la red por zona. La API las lee en milisegundos en lugar de calcularlas en cada pedido. Este diseño es habitual y anticipa la idea de un feature store: las mismas variables para entrenar y para predecir."},

    {"tipo": "metricas", "titulo": "Requisitos del servicio", "imagen": "tableros",
     "subtitulo": "Los números que guían el diseño de la API de Conecta",
     "items": [
         {"valor": "300", "etiqueta": "Milisegundos de latencia p95 por predicción"},
         {"valor": "20.000", "etiqueta": "Reclamos en un día normal"},
         {"valor": "500", "etiqueta": "Reclamos por minuto en un corte masivo"},
         {"valor": "99,5%", "etiqueta": "Disponibilidad mensual"},
     ],
     "nota": "Requisitos de un caso ficticio: en el TP cada grupo define los suyos.",
     "notas": "Estos son requisitos no funcionales de Conecta, que definimos en la unidad 1. El p95 de 300 milisegundos significa que el 95 por ciento de los pedidos se responde en menos de ese tiempo. 20.000 reclamos por día son unos 14 por minuto en promedio, pero en un corte masivo pueden llegar 500 por minuto: el servicio tiene que escalar para el pico, no para el promedio. Una disponibilidad del 99,5 por ciento permite unas 3,6 horas sin servicio por mes."},

    {"tipo": "tabla", "titulo": "Serializar el modelo",
     "subtitulo": "Guardar el pipeline entrenado para cargarlo en el servicio",
     "encabezados": ["Formato", "A favor", "Cuidado"],
     "anchos": [2.2, 4.8, 4.9],
     "filas": [
         ["pickle", "Guarda casi cualquier objeto de Python", "Cargar un archivo ajeno puede ejecutar código"],
         ["joblib", "Eficiente con arreglos grandes de NumPy", "Mismos riesgos que pickle"],
         ["ONNX", "Portable entre lenguajes y entornos", "No todo se convierte: verificar resultados"],
         ["Regla", "Misma versión de librerías al guardar y cargar", "Guardar el pipeline, no solo el modelo"],
     ],
     "notas": "pickle y joblib guardan el objeto de Python tal cual, incluido el pipeline completo con el preprocesamiento. Su riesgo es de seguridad: al cargar un archivo se puede ejecutar código arbitrario, así que solo se cargan archivos propios. Además dependen de la versión: un modelo guardado con una versión de scikit-learn puede no cargar en otra. ONNX es un formato abierto que representa el modelo como un grafo de operaciones y se ejecuta con ONNX Runtime desde otros lenguajes; para scikit-learn se convierte con skl2onnx, y hay que comparar las predicciones antes y después."},

    {"tipo": "diagrama", "titulo": "Una API de predicción",
     "subtitulo": "Un pedido HTTP entra, se valida, se predice y vuelve en JSON",
     "nodos": [
         {"id": "cl", "texto": "Sistema de reclamos", "x": 0.7, "y": 3.3, "w": 1.9, "h": 1.1, "estilo": "celeste"},
         {"id": "mk", "texto": "Servicio FastAPI", "x": 3.9, "y": 1.7, "w": 5.8, "h": 4.65, "estilo": "marco"},
         {"id": "v", "texto": "Validar la entrada con Pydantic", "x": 4.3, "y": 2.3, "w": 5.0, "h": 0.95},
         {"id": "m", "texto": "Pipeline: preprocesar y predecir", "x": 4.3, "y": 3.75, "w": 5.0, "h": 0.95, "estilo": "negro"},
         {"id": "r", "texto": "Respuesta 200: urgente y probabilidad", "x": 4.3, "y": 5.2, "w": 5.0, "h": 0.95},
         {"id": "e", "texto": "Error 422 con el campo inválido", "x": 10.3, "y": 2.3, "w": 2.35, "h": 0.95, "estilo": "oscuro", "size": 14},
     ],
     "flechas": [["cl", "mk", "POST /predict"], ["v", "m"], ["m", "r"], ["v", "e"]],
     "nota": "REST: recursos por URL, verbos HTTP, JSON y códigos de estado estándar.",
     "notas": "El sistema de reclamos de Conecta manda un POST a /predict con el reclamo en JSON. FastAPI valida el cuerpo contra el modelo de Pydantic; si falta un campo o tiene un valor inválido, responde 422 sin llegar al modelo. Si la entrada es válida, el pipeline preprocesa y predice, y la API devuelve 200 con la prioridad. Usar los códigos de estado estándar permite que el cliente distinga un error suyo, los 4xx, de una falla del servicio, los 5xx."},

    {"tipo": "filas", "titulo": "El contrato de la API",
     "subtitulo": "Lo que el servicio promete recibir y devolver",
     "ancho_etiqueta": 2.4,
     "filas": [
         ["Entrada", "tipo, plan, zona, antigüedad, reclamos previos, red degradada"],
         ["Reglas", "tipo ∈ {corte, lentitud, factura}; antigüedad ≥ 0; red 0 o 1"],
         ["Salida", "urgente (sí o no) y probabilidad entre 0 y 1"],
         ["Errores", "422 si la entrada no cumple; 5xx si falla el servicio"],
         ["Versión", "Ruta /v1 y campos nuevos siempre opcionales"],
     ],
     "notas": "El contrato es un acuerdo entre el equipo del modelo y quienes lo consumen. Con Pydantic queda escrito en el código: tipos, valores permitidos y rangos, y FastAPI publica además la documentación en /docs. La salida también tiene un modelo, para no devolver por error algo distinto. Si mañana agregamos el texto del reclamo como entrada, lo hacemos opcional o publicamos una versión nueva de la ruta, para no romper a los clientes que ya existen."},

    {"tipo": "cajas", "titulo": "Docker",
     "subtitulo": "El servicio y todo lo que necesita, en una unidad portable",
     "lado": "der",
     "cajas": [
         {"titulo": "Dockerfile", "items": ["La receta: imagen base, dependencias, código"]},
         {"titulo": "Imagen", "items": ["Plantilla inmutable en capas, con etiqueta"]},
         {"titulo": "Contenedor", "items": ["Una imagen en ejecución, aislada"]},
     ],
     "imagen": "bloques",
     "notas": "El Dockerfile describe paso a paso cómo construir el entorno: partir de una imagen con Python, instalar las dependencias fijadas, copiar el código y el modelo, e indicar el comando de arranque. docker build produce una imagen, que es inmutable y se identifica con un nombre y una etiqueta, como conecta-api 1.0. docker run crea un contenedor a partir de esa imagen. Así se termina el problema de que en mi máquina funciona: la misma imagen corre igual en la notebook, en el servidor de prueba y en producción."},

    {"tipo": "letras", "titulo": "Kubernetes en cuatro ideas",
     "subtitulo": "Orquestar muchos contenedores en varias máquinas",
     "imagen": "red_personas",
     "items": [
         {"letra": "P", "titulo": "Pod", "texto": "La unidad mínima: uno o más contenedores"},
         {"letra": "D", "titulo": "Deployment", "texto": "Mantiene n réplicas y las actualiza de a poco"},
         {"letra": "S", "titulo": "Service", "texto": "Una dirección estable que reparte el tráfico"},
         {"letra": "H", "titulo": "HPA", "texto": "Agrega o quita réplicas según la carga"},
     ],
     "notas": "Un contenedor solo no alcanza para producción: si se cae, nadie lo levanta, y en un corte masivo no da abasto. Kubernetes declara el estado deseado y lo mantiene. El Pod es la unidad mínima. El Deployment asegura que haya, por ejemplo, tres réplicas de la API de Conecta y permite actualizarlas de a una. El Service da un nombre estable y balancea entre réplicas. El HorizontalPodAutoscaler sube a diez réplicas si el CPU pasa de un umbral durante el pico y vuelve a bajar después."},

    {"tipo": "tarjetas", "titulo": "Errores frecuentes al servir",
     "subtitulo": "Lo que suele fallar la primera vez",
     "tarjetas": [
         {"titulo": "Preproceso", "items": ["Código duplicado en el servicio",
                                                     "Solución: servir el pipeline"]},
         {"titulo": "Versiones", "items": ["Otra versión de scikit-learn",
                                          "Solución: fijarlas en la imagen"]},
         {"titulo": "Carga lenta", "items": ["Leer el modelo en cada llamada",
                                                  "Solución: cargar al iniciar"]},
         {"titulo": "Visibilidad", "items": ["Sin /health ni registros",
                                                "Solución: loguear cada pedido"]},
     ],
     "imagen": "riesgo",
     "alto": 2.6,
     "notas": "El primero es reescribir el preprocesamiento en el servicio: cualquier diferencia con el entrenamiento cambia las predicciones sin dar error. Por eso servimos el pipeline completo. El segundo es entrenar con una versión de las librerías y servir con otra. El tercero es cargar el archivo del modelo en cada pedido, que multiplica la latencia. El cuarto es no tener un endpoint de salud para que Kubernetes sepa si el servicio está vivo, ni registros de cada predicción, que necesitamos para monitorear la clase que viene."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "API con FastAPI y Docker",
     "notas": "Pasamos a la parte práctica."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Servimos el modelo de prioridad de Conecta desde un contenedor",
     "imagen": "codigo",
     "objetivo": "Exponer el pipeline entrenado como una API con contrato validado y correrla en Docker.",
     "pasos": ["Guardar el pipeline con joblib.dump en modelo.joblib",
               "Escribir el contrato con Pydantic y main.py con FastAPI",
               "Probar en local con uvicorn main:app --reload",
               "Escribir el Dockerfile y construir la imagen",
               "Correr el contenedor y probar con curl"],
     "herramientas": ["FastAPI", "Pydantic", "Docker", "curl"],
     "notas": "Usamos el pipeline elegido la clase pasada; si no lo tienen, entrenen la regresión logística sobre el preprocesador y guárdenla con joblib.dump. Primero prueben la API sin Docker con uvicorn y abran localhost 8000 barra docs para ver la documentación generada. Recién cuando funciona, la empaquetan. En requirements.txt fijen la misma versión de scikit-learn con la que guardaron el modelo."},

    {"tipo": "codigo", "titulo": "El contrato",
     "subtitulo": "Entrada y salida de la API como modelos de Pydantic",
     "archivo": "contrato.py",
     "codigo": """from typing import Literal

from pydantic import BaseModel, Field

class Reclamo(BaseModel):
    tipo: Literal["corte", "lentitud", "factura"]
    plan: Literal["basico", "hogar", "pro"]
    zona: str
    antiguedad_meses: float = Field(ge=0)
    reclamos_previos: int = Field(ge=0)
    red_degradada: int = Field(ge=0, le=1)

class Prioridad(BaseModel):
    urgente: bool
    probabilidad: float""",
     "explicacion": ["Literal limita los valores válidos", "Field fija rangos: ge, le",
                     "Los nombres coinciden con las columnas", "Prioridad es el contrato de salida"],
     "notas": "Reclamo describe la entrada: Literal restringe el tipo y el plan a valores conocidos, y Field impone rangos, como una antigüedad no negativa o una red degradada que solo puede valer 0 o 1. Los nombres de los campos son los mismos que las columnas con las que se entrenó el pipeline, porque el ColumnTransformer selecciona columnas por nombre. Prioridad describe la salida. Tener el contrato en un archivo aparte permite reutilizarlo en las pruebas y en otros servicios."},

    {"tipo": "codigo", "titulo": "La API",
     "subtitulo": "Un endpoint de salud y uno de predicción",
     "archivo": "main.py",
     "codigo": """import joblib
import pandas as pd
from fastapi import FastAPI
from contrato import Prioridad, Reclamo

app = FastAPI(title="Conecta: prioridad de reclamos")
modelo = joblib.load("modelo.joblib")  # una sola vez, al iniciar

@app.get("/health")
def salud() -> dict:
    return {"estado": "ok"}

@app.post("/predict")
def predecir(r: Reclamo) -> Prioridad:
    p = float(modelo.predict_proba(pd.DataFrame([r.model_dump()]))[0, 1])
    return Prioridad(urgente=p >= 0.5, probabilidad=round(p, 3))""",
     "explicacion": ["El modelo se carga al iniciar", "/health indica si el servicio vive",
                     "El tipo del parámetro valida la entrada", "El tipo de retorno valida la salida",
                     "El pipeline recibe un DataFrame"],
     "notas": "El modelo se carga una sola vez, cuando se importa el módulo, y no en cada pedido. El endpoint /health permite que Docker o Kubernetes sepan si el servicio está vivo. En /predict, FastAPI valida el cuerpo contra Reclamo y responde 422 si no cumple; el tipo de retorno, Prioridad, funciona como modelo de respuesta. Armamos un DataFrame de una fila con model_dump y pedimos la probabilidad de la clase urgente. El umbral de 0,5 es provisorio: en la unidad 5 lo elegimos con la matriz de costos."},

    {"tipo": "filas", "titulo": "Antes de empaquetar",
     "subtitulo": "Probamos la API en la máquina, sin Docker",
     "ancho_etiqueta": 2.6,
     "filas": [
         ["Levantar", "uvicorn main:app --reload"],
         ["Documentación", "Abrir localhost:8000/docs y probar desde ahí"],
         ["Caso válido", "Un corte con red degradada: urgente, probabilidad 0,934"],
         ["Caso inválido", "Tipo igual a otro: 422 con el campo y los valores permitidos"],
         ["Salud", "GET /health devuelve el estado ok"],
     ],
     "notas": "Antes de construir la imagen, verifiquen que la API funciona en la máquina: es más rápido encontrar errores sin Docker de por medio. FastAPI genera una documentación interactiva en /docs a partir de los modelos de Pydantic, donde se puede probar cada endpoint. Prueben un caso válido y uno inválido, y anoten la respuesta. Con el modelo del laboratorio, el reclamo de ejemplo da urgente con probabilidad 0,934."},

    {"tipo": "codigo", "titulo": "Al contenedor",
     "subtitulo": "Dockerfile, construcción, ejecución y una prueba con curl",
     "archivo": "Dockerfile y terminal",
     "codigo": """# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py contrato.py modelo.joblib ./
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# Terminal
docker build -t conecta-api:1.0 .
docker run -d -p 8000:8000 --name conecta conecta-api:1.0
curl -X POST localhost:8000/predict \\
  -H "Content-Type: application/json" \\
  -d '{"tipo": "corte", "plan": "hogar", "zona": "sur",
       "antiguedad_meses": 14, "reclamos_previos": 3,
       "red_degradada": 1}'
# {"urgente":true,"probabilidad":0.934}""",
     "explicacion": ["Imagen base liviana", "Dependencias antes que el código: caché",
                     "0.0.0.0 para aceptar conexiones externas", "-p mapea el puerto del host",
                     "Probar también un tipo inválido"],
     "notas": "Copiamos requirements.txt e instalamos antes de copiar el código, así Docker reutiliza esa capa cuando solo cambia el código. Uvicorn escucha en 0.0.0.0 para aceptar conexiones desde fuera del contenedor, y docker run con -p conecta el puerto 8000 de la máquina con el del contenedor. La prueba con curl devuelve urgente verdadero con probabilidad 0,934 para un corte con red degradada y tres reclamos previos. Prueben también con tipo igual a otro y verifiquen que responde 422."},

    {"tipo": "tabla", "titulo": "Hacia la Entrega 3",
     "subtitulo": "Servicio en producción, para la semana 11",
     "encabezados": ["Pieza", "Después de hoy", "Falta"],
     "anchos": [2.4, 4.8, 4.7],
     "filas": [
         ["API", "Endpoint /predict con contrato validado", "Endpoint /health y registros"],
         ["Contenedor", "Dockerfile que sirve el modelo", "Servir el modelo registrado en MLflow"],
         ["Calidad", "Prueba manual con curl", "Pruebas automáticas y CI (clase 9)"],
         ["Versionado", "Código en Git", "Datos y modelos versionados (clase 9)"],
     ],
     "notas": "La Entrega 3 es en la semana 11, después del parcial, y vale el 20 por ciento del TP. Con lo de hoy ya tienen la mitad: la API con contrato y el contenedor. La clase que viene sumamos pruebas automáticas, integración continua, versionado de datos con DVC y monitoreo. Aprovechen la semana para aplicar el laboratorio al modelo de su grupo."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Conecta quiere priorizar cada reclamo en el momento en que entra. ¿Qué patrón conviene?",
     "imagen": "quiz",
     "opciones": ["Lote, una vez por noche", "Tiempo real, con una API",
                  "Edge, dentro del router", "Entrenar un modelo por reclamo"],
     "correcta": 1,
     "notas": "La predicción se necesita en el momento del reclamo y las entradas, como el texto y el estado de la red, recién existen entonces: hace falta tiempo real con una API. El lote dejaría reclamos urgentes esperando hasta la noche. El edge no tiene sentido porque el reclamo entra por los sistemas de Conecta, no por el router. Entrenar un modelo por reclamo confunde entrenamiento con predicción."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "La API recibe un reclamo con tipo igual a otro. ¿Qué debería responder?",
     "imagen": "verdadero_falso",
     "opciones": ["200 con prioridad baja por defecto", "500, error interno del servidor",
                  "422, indicando el campo inválido", "200, ignorando el campo"],
     "correcta": 2,
     "notas": "El error es del cliente, que no cumplió el contrato, así que corresponde un 4xx; FastAPI con Pydantic responde 422 e indica el campo y los valores permitidos. Devolver 200 con un valor por defecto esconde el problema y puede dejar un reclamo urgente como baja prioridad. Un 500 indica una falla del servicio, que no es el caso. Ignorar el campo haría que el pipeline falle o prediga con información incompleta."},

    {"tipo": "cierre", "detalle": "MLOps: versionado, CI/CD, monitoreo, deriva y reentrenamiento",
     "notas": "La próxima clase completamos la unidad 4 con MLOps: versionado de datos y modelos, integración continua, monitoreo y deriva. Es la última clase antes del parcial de la semana 10."},
]
