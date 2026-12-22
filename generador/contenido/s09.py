ARCHIVO = "DSIA_S09_MLOps_monitoreo_y_reentrenamiento"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "MLOps: versionado, CI/CD, monitoreo y reentrenamiento",
     "notas": "Cerramos la unidad 4. La clase pasada pusimos el modelo de Conecta en una API dentro de un contenedor; hoy vemos cómo mantenerlo vivo: versionar todo lo que lo define, automatizar las pruebas y el despliegue, monitorear el servicio y los datos, detectar la deriva y decidir cuándo reentrenar. En el laboratorio armamos un pipeline de integración continua y un monitor de deriva. Es la última clase antes del parcial."},

    {"tipo": "filas", "titulo": "¿Qué vamos a ver hoy?",
     "subtitulo": "Seis prácticas para operar un modelo en producción",
     "ancho_etiqueta": 2.6,
     "filas": [
         ["Versionar", "Código, datos y modelos, con un registro de modelos"],
         ["Automatizar", "CI/CD con pruebas de datos, de modelo y de servicio"],
         ["Servir datos", "Feature stores para entrenar y predecir con lo mismo"],
         ["Monitorear", "Servicio, calidad de datos y deriva"],
         ["Reaccionar", "Reentrenar y desplegar con canary o en sombra"],
         ["Operar", "Secretos, escalado y costo por predicción"],
     ],
     "notas": "MLOps es aplicar a los sistemas de aprendizaje automático las prácticas de DevOps, sumando lo que el software tradicional no tiene: los datos y los modelos también cambian y también se versionan, se prueban y se monitorean. Recorremos seis prácticas en el orden en que aparecen en la vida del modelo de prioridad de Conecta. Todas forman parte de la Entrega 3 del TP y del ejercicio 4 del parcial."},

    {"tipo": "tabla", "titulo": "¿Qué se versiona?",
     "subtitulo": "Todo lo que hace falta para reconstruir una predicción",
     "encabezados": ["Qué", "Con qué", "En Conecta"],
     "anchos": [2.3, 3.4, 6.2],
     "filas": [
         ["Código", "Git", "Commits, ramas y una etiqueta por versión del servicio"],
         ["Datos", "DVC", "dvc add de los reclamos y dvc push a un almacenamiento remoto"],
         ["Modelos", "MLflow Model Registry", "Versiones numeradas y alias champion"],
         ["Entorno", "requirements y Docker", "Imagen conecta-api con la etiqueta del commit"],
         ["Configuración", "Archivos en Git", "Umbral de urgencia y rutas fuera del código"],
     ],
     "notas": "Para explicar por qué el modelo predijo algo hace tres meses necesitamos el código, los datos, el modelo, el entorno y la configuración de ese momento. Git no sirve para archivos grandes, por eso usamos DVC: dvc add data/raw/reclamos.csv calcula un hash y crea un archivo reclamos.csv.dvc chico, que se guarda en Git, mientras los datos van a un almacenamiento remoto con dvc push. Con git checkout de un commit viejo y dvc checkout recuperamos los datos exactos de ese momento. El modelo se versiona en el registro de MLflow que vimos en la clase 7."},

    {"tipo": "diagrama", "titulo": "Registro de modelos",
     "subtitulo": "El servicio pide un alias, no un archivo",
     "nodos": [
         {"id": "run", "texto": "Run de MLflow con sus métricas", "x": 0.7, "y": 2.8, "w": 2.15, "h": 1.3, "estilo": "celeste"},
         {"id": "v4", "texto": "Versión 4: candidata", "x": 3.2, "y": 2.8, "w": 2.15, "h": 1.3},
         {"id": "val", "texto": "¿Mejor que el champion?", "x": 5.7, "y": 2.8, "w": 2.15, "h": 1.3, "estilo": "negro"},
         {"id": "al", "texto": "Alias champion pasa a v4", "x": 8.2, "y": 2.8, "w": 2.15, "h": 1.3},
         {"id": "sv", "texto": "Servicio carga @champion", "x": 10.5, "y": 2.8, "w": 2.15, "h": 1.3, "estilo": "oscuro"},
         {"id": "v3", "texto": "Si falla: el alias vuelve a v3", "x": 8.2, "y": 4.95, "w": 2.15, "h": 1.2, "estilo": "nota"},
     ],
     "flechas": [["run", "v4"], ["v4", "val"], ["val", "al", "sí"], ["al", "sv"], ["al", "v3", "rollback"]],
     "nota": "URI estable: models:/conecta-prioridad@champion. Cambiar de modelo es mover el alias.",
     "notas": "Cuando un run da un buen resultado, registramos su modelo y queda como una nueva versión numerada del modelo conecta-prioridad. Una validación automática lo compara con el champion actual sobre datos recientes. Si es mejor, movemos el alias champion a la versión nueva; el servicio siempre carga models:/conecta-prioridad@champion, así que no hay que cambiar código. Si algo sale mal, volver atrás es mover el alias a la versión anterior. MLflow reemplazó las antiguas etapas Staging y Production por estos alias."},

    {"tipo": "tarjetas", "titulo": "Tres tipos de pruebas",
     "subtitulo": "En ML no alcanza con probar el código",
     "tarjetas": [
         {"titulo": "Datos", "items": ["Esquema y tipos", "Rangos y nulos", "Categorías conocidas"]},
         {"titulo": "Modelo", "items": ["Le gana a la referencia", "No es peor que el champion",
                                       "Casos críticos conocidos"]},
         {"titulo": "Servicio", "items": ["Contrato y errores 422", "Latencia dentro del límite",
                                         "La imagen arranca"]},
     ],
     "nota": "Las tres corren solas en cada cambio: si una falla, no se despliega.",
     "imagen": "verdadero_falso",
     "alto": 2.4,
     "notas": "Las pruebas de datos verifican que los reclamos nuevos tengan las columnas y tipos esperados, antigüedades no negativas, pocos nulos y tipos de reclamo conocidos; herramientas como Great Expectations o pandera ayudan. Las pruebas de modelo verifican que el AUC supere a la referencia y al champion, y que casos críticos, como un corte con red degradada y muchos reclamos previos, salgan urgentes. Las pruebas de servicio verifican el contrato de la API, los errores y la latencia. Hoy en el laboratorio escribimos las de servicio."},

    {"tipo": "diagrama", "titulo": "CI/CD para ML",
     "subtitulo": "Cada cambio se prueba y se despliega de forma automática",
     "nodos": [
         {"id": "p", "texto": "git push o pull request", "x": 0.7, "y": 2.0, "w": 2.2, "h": 1.0, "estilo": "celeste"},
         {"id": "ci", "texto": "CI: GitHub Actions", "x": 3.4, "y": 1.7, "w": 4.2, "h": 4.0, "estilo": "marco"},
         {"id": "t1", "texto": "Pruebas de datos", "x": 3.7, "y": 2.3, "w": 3.6, "h": 0.85},
         {"id": "t2", "texto": "Pruebas de modelo", "x": 3.7, "y": 3.4, "w": 3.6, "h": 0.85},
         {"id": "t3", "texto": "Pruebas de servicio", "x": 3.7, "y": 4.5, "w": 3.6, "h": 0.85},
         {"id": "im", "texto": "Construir y publicar la imagen", "x": 8.2, "y": 2.0, "w": 2.0, "h": 1.0, "estilo": "negro", "size": 14},
         {"id": "st", "texto": "Desplegar en staging", "x": 10.6, "y": 2.0, "w": 2.0, "h": 1.0},
         {"id": "pr", "texto": "Producción con canary", "x": 10.6, "y": 4.4, "w": 2.0, "h": 1.0, "estilo": "oscuro"},
     ],
     "flechas": [["p", "ci"], ["ci", "im"], ["im", "st"], ["st", "pr"]],
     "nota": "CI: integrar y probar cada cambio. CD: entregar o desplegar sin pasos manuales.",
     "notas": "Integración continua significa que cada push o pull request dispara un flujo que instala el entorno y corre las pruebas; si algo falla, el cambio no se integra. Entrega continua significa que, si todo pasa, se construye la imagen con la etiqueta del commit, se publica en un registro de contenedores y se despliega primero en un entorno de prueba, staging, y después en producción de forma gradual. En ML, el flujo puede dispararse también por datos nuevos o por una alerta de deriva, no solo por cambios de código. GitHub Actions describe este flujo en un archivo YAML dentro del repositorio."},

    {"tipo": "cajas", "titulo": "Feature store",
     "subtitulo": "Las mismas variables para entrenar y para predecir",
     "lado": "der",
     "cajas": [
         {"titulo": "Problema", "items": ["Variables calculadas dos veces",
                                         "Diferencias entre entrenar y servir"]},
         {"titulo": "Solución", "items": ["Una definición por variable",
                                         "Tienda offline: historia para entrenar",
                                         "Tienda online: lectura en milisegundos"]},
     ],
     "imagen": "tableros",
     "notas": "Variables como reclamos del cliente en los últimos 30 días se calculan en el entrenamiento con SQL sobre el historial y en el servicio con otro código: cualquier diferencia degrada el modelo sin dar error. Un feature store define cada variable una sola vez y la sirve en dos tiendas. La offline guarda la historia y permite reconstruir el valor que tenía una variable en una fecha pasada, sin fuga. La online guarda el último valor de cada cliente para que la API lo lea en milisegundos. Feast es una opción de código abierto; para el TP alcanza con una tabla precalculada."},

    {"tipo": "tabla", "titulo": "¿Qué monitorear?",
     "subtitulo": "Cuatro capas, cada una con su alerta",
     "encabezados": ["Capa", "Qué medir", "Alerta de ejemplo"],
     "anchos": [2.2, 5.2, 4.5],
     "filas": [
         ["Servicio", "Latencia p95, errores 5xx, pedidos por minuto", "p95 > 300 ms durante 10 minutos"],
         ["Datos", "Nulos, rangos, categorías nuevas, deriva", "PSI > 0,25 en alguna variable"],
         ["Modelo", "Distribución de predicciones; AUC con etiquetas", "La proporción de urgentes se duplica"],
         ["Negocio", "Tiempo de resolución, reclamos repetidos", "Reclamos repetidos suben un 20%"],
     ],
     "notas": "El servicio puede responder rápido y sin errores mientras predice mal, por eso se monitorea en cuatro capas. Las métricas del servicio se obtienen de los registros de cada pedido, por ejemplo con Prometheus y Grafana. La calidad de datos compara lo que llega con lo que vio el entrenamiento. El desempeño del modelo necesita etiquetas, que en Conecta llegan cuando el reclamo se cierra, días después; mientras tanto miramos la distribución de las predicciones. Las métricas de negocio cierran el circuito con lo que definimos en la unidad 1."},

    {"tipo": "grafico", "titulo": "Deriva de datos con PSI",
     "subtitulo": "Tipo de reclamo: entrenamiento contra esta semana, en % del total",
     "tipo_grafico": "barras",
     "categorias": ["Corte", "Lentitud", "Facturación"],
     "series": {"Entrenamiento": [30, 45, 25], "Esta semana": [50, 33, 17]},
     "eje_y": "% de reclamos",
     "y_min": 0, "y_max": 60,
     "comentario": ["PSI = Σ (a − r) · ln(a / r)", "Menos de 0,1: estable",
                    "De 0,1 a 0,25: moderada", "Más de 0,25: grande",
                    "Acá da 0,170: moderada"],
     "notas": "El índice de estabilidad poblacional compara la distribución actual, a, con la de referencia, r, categoría por categoría o por intervalos. Acá, después de una tormenta, los cortes pasan del 30 al 50 por ciento. Sumando los tres términos: 0,102 por los cortes, 0,037 por la lentitud y 0,031 por la facturación, da 0,170. Los umbrales de 0,1 y 0,25 son una regla práctica muy difundida, no un resultado estadístico: cada equipo los ajusta. Para variables numéricas se arman intervalos con los deciles de la referencia, como haremos en el laboratorio."},

    {"tipo": "cajas", "titulo": "Datos o concepto",
     "subtitulo": "Dos derivas distintas, que se detectan de forma distinta",
     "cajas": [
         {"titulo": "Deriva de datos", "items": ["Cambia P(X): lo que entra",
                                                "Ej.: una tormenta trae más cortes",
                                                "Sin etiquetas: PSI o prueba KS"]},
         {"titulo": "Deriva de concepto", "items": ["Cambia P(y | X): la relación",
                                                   "Ej.: un nuevo SLA para el plan pro",
                                                   "Con etiquetas: caída del desempeño"]},
     ],
     "imagen": "lupa_datos",
     "notas": "En la deriva de datos cambia la distribución de las entradas: más cortes, más clientes nuevos. Se detecta en cuanto llegan los datos, con PSI o con la prueba de Kolmogorov-Smirnov, que compara dos distribuciones numéricas con la máxima distancia entre sus funciones de distribución acumulada. En la deriva de concepto cambia la relación entre entradas y etiqueta: si Conecta promete al plan pro resolver la lentitud en cuatro horas, esos reclamos pasan a ser urgentes aunque las entradas sean las mismas. Esa solo se ve con etiquetas, como una caída del AUC. En la unidad 7 vemos detectores en línea."},

    {"tipo": "cajas", "titulo": "Etiquetas tardías y sesgadas",
     "subtitulo": "Para medir el desempeño real hacen falta etiquetas, y casi nunca llegan limpias",
     "cajas": [
         {"titulo": "Llegan tarde", "items": ["Se conocen días o meses después",
                                             "Mientras tanto: deriva de entradas y de predicciones",
                                             "Métricas intermedias, como el atraso en la primera cuota"]},
         {"titulo": "Llegan sesgadas", "items": ["Solo se etiqueta lo que el sistema dejó pasar",
                                                "Fraude: solo de lo investigado · Mora: solo de lo aprobado",
                                                "Muestra al azar sin filtrar o grupo de exploración"]},
     ],
     "imagen": "lupa_datos",
     "notas": "En Conecta sabemos si un reclamo era urgente cuando se cierra, días después. En un sistema de crédito, el "
              "incumplimiento se conoce meses después, y en uno de fraude, cuando termina la investigación. Mientras "
              "tanto se vigilan las entradas y la distribución de las predicciones, y se buscan métricas intermedias. "
              "El problema más serio es el sesgo de selección: el sistema decide qué casos llegan a tener etiqueta. Solo "
              "sabemos si pagó quien recibió el crédito, y solo sabemos si había fraude en los reclamos que se "
              "investigaron. Si reentrenamos solo con eso, el modelo aprende de una muestra que él mismo eligió. Se "
              "corrige etiquetando una pequeña muestra al azar, sin pasar por el modelo, o con una franja de exploración "
              "controlada. En crédito, esta técnica se conoce como inferencia de rechazados."},

    {"tipo": "pasos", "titulo": "¿Cuándo reentrenar?",
     "subtitulo": "Periódico o por disparador, pero siempre con validación",
     "pasos": [
         {"titulo": "Disparador", "texto": "El calendario o una alerta"},
         {"titulo": "Datos", "texto": "Ventana reciente con etiquetas"},
         {"titulo": "Reentrenar", "texto": "Mismo pipeline, nuevo run"},
         {"titulo": "Validar", "texto": "Contra el champion, con datos recientes"},
         {"titulo": "Desplegar", "texto": "Canary y después el alias"},
     ],
     "nota": "Periódico: simple y predecible. Por disparador: reacciona a la deriva y ahorra cómputo.",
     "imagen": "calendario",
     "alto": 1.4,
     "notas": "El reentrenamiento periódico, por ejemplo cada mes, es simple y predecible, pero puede llegar tarde a un cambio brusco o reentrenar sin necesidad. El reentrenamiento por disparador corre cuando una alerta lo pide, como un PSI alto o una caída del AUC. En ambos casos el ciclo es el mismo: tomar una ventana reciente con etiquetas, reentrenar con el mismo pipeline, validar contra el champion y desplegar de forma gradual. Reentrenar sin validar puede empeorar el sistema, por ejemplo si los datos nuevos vienen con un error de carga."},

    {"tipo": "diagrama", "titulo": "Canary y sombra",
     "subtitulo": "Dos formas de probar un modelo nuevo con tráfico real",
     "nodos": [
         {"id": "mc", "texto": "Canary", "x": 0.7, "y": 1.7, "w": 6.0, "h": 4.7, "estilo": "marco"},
         {"id": "t1", "texto": "Reclamos", "x": 0.95, "y": 3.5, "w": 1.5, "h": 0.95, "estilo": "celeste"},
         {"id": "r1", "texto": "Router", "x": 2.85, "y": 3.5, "w": 1.3, "h": 0.95, "estilo": "negro"},
         {"id": "c1", "texto": "v3 champion: 95%", "x": 4.5, "y": 2.35, "w": 2.0, "h": 1.0},
         {"id": "n1", "texto": "v4 nueva: 5%", "x": 4.5, "y": 4.6, "w": 2.0, "h": 1.0, "estilo": "oscuro"},
         {"id": "ms", "texto": "Sombra", "x": 7.0, "y": 1.7, "w": 5.7, "h": 4.7, "estilo": "marco"},
         {"id": "t2", "texto": "Reclamos", "x": 7.3, "y": 3.5, "w": 1.5, "h": 0.95, "estilo": "celeste"},
         {"id": "c2", "texto": "v3 responde al cliente", "x": 9.6, "y": 2.35, "w": 2.8, "h": 1.0},
         {"id": "n2", "texto": "v4 predice y solo se registra", "x": 9.6, "y": 4.6, "w": 2.8, "h": 1.0, "estilo": "oscuro"},
     ],
     "flechas": [["t1", "r1"], ["r1", "c1"], ["r1", "n1"], ["t2", "c2"], ["t2", "n2", "copia"]],
     "nota": "Canary arriesga a pocos clientes; sombra no arriesga a nadie, pero no mide el efecto real.",
     "notas": "En un despliegue canary, el modelo nuevo atiende una fracción chica del tráfico, por ejemplo el 5 por ciento; si sus métricas son buenas, la fracción sube hasta reemplazar al anterior, y si no, se vuelve atrás. En modo sombra, el modelo nuevo recibe una copia de todos los pedidos y predice, pero su respuesta no se usa: solo se registra para compararla con la del modelo actual. La sombra no tiene riesgo para los clientes, pero no permite medir el efecto en el negocio, porque las decisiones las sigue tomando v3. En Conecta conviene empezar en sombra y pasar a canary."},

    {"tipo": "cajas", "titulo": "Seguridad y costos",
     "subtitulo": "Lo que se olvida hasta que llega la factura o el incidente",
     "cajas": [
         {"titulo": "Secretos", "items": ["Nunca en el código ni en Git",
                                         "Variables de entorno o un gestor",
                                         "En GitHub: secrets del repositorio"]},
         {"titulo": "Costo por predicción", "items": ["Costo del servicio / predicciones",
                                                     "USD 72 / 600.000 = USD 0,00012",
                                                     "Escalar según la demanda"]},
     ],
     "imagen": "seguridad",
     "notas": "Las credenciales del almacenamiento de DVC, de la base de datos o de la API de un LLM no se escriben en el código ni se suben a Git: se pasan como variables de entorno desde un gestor de secretos, y en GitHub Actions se cargan como secrets del repositorio. Para el costo usamos números ilustrativos: dos réplicas a USD 0,05 por hora durante 720 horas son USD 72 por mes; con 20.000 reclamos por día, unas 600.000 predicciones, el costo por predicción es de USD 0,00012. Si en cambio cada reclamo pasara por un LLM de pago, el costo crecería con cada token, y conviene compararlo con el valor de priorizar bien. El autoescalado ajusta las réplicas a la demanda."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Pipeline de CI/CD y monitoreo básico",
     "notas": "Pasamos a la parte práctica."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Un monitor de deriva y un pipeline de integración continua",
     "imagen": "computadora",
     "objetivo": "Detectar deriva, registrar cada pedido, versionar los datos y correr las pruebas en cada push.",
     "pasos": ["Calcular PSI y KS de la antigüedad",
               "Escribir pruebas del contrato y correrlas con pytest",
               "Crear el workflow y revisar la pestaña Actions",
               "Registrar cada pedido en JSON y exponer /metrics",
               "Versionar los datos con DVC"],
     "herramientas": ["SciPy", "pytest", "GitHub", "DVC"],
     "notas": "Trabajamos sobre el repositorio de la clase pasada, con main.py y el modelo. El monitor de deriva usa datos simulados; en el TP lo aplican a los registros de su servicio. Las pruebas usan TestClient de FastAPI, que llama a la API sin levantar un servidor. Corran pytest con python -m para que encuentre main.py en la raíz del repositorio."},

    {"tipo": "codigo", "titulo": "Monitor de deriva",
     "subtitulo": "PSI con intervalos por deciles y prueba de Kolmogorov-Smirnov",
     "archivo": "monitoreo/psi.py",
     "codigo": """import numpy as np
from scipy.stats import ks_2samp

def psi(ref, act, bins=10):
    \"\"\"Population Stability Index con cortes en los deciles de ref.\"\"\"
    cortes = np.quantile(ref, np.linspace(0, 1, bins + 1))
    cortes[0], cortes[-1] = -np.inf, np.inf
    r = np.histogram(ref, cortes)[0] / len(ref)
    a = np.histogram(act, cortes)[0] / len(act)
    r, a = np.clip(r, 1e-6, None), np.clip(a, 1e-6, None)
    return float(np.sum((a - r) * np.log(a / r)))

rng = np.random.default_rng(7)
ref = rng.gamma(2, 20, 5000)  # antigüedad al entrenar (meses)
hoy = rng.gamma(2, 14, 1000)  # esta semana: más clientes nuevos
valor = psi(ref, hoy)
ks = ks_2samp(ref, hoy)
print(f"PSI {valor:.3f} | KS {ks.statistic:.3f} | p {ks.pvalue:.1e}")
if valor > 0.25:
    print("ALERTA: deriva grande en antiguedad_meses")
print(f"Control sin deriva: PSI {psi(ref, rng.gamma(2, 20, 1000)):.3f}")""",
     "explicacion": ["Cortes en los deciles de la referencia", "Extremos abiertos para valores nuevos",
                     "clip evita dividir por cero", "KS compara las distribuciones",
                     "Un control sin deriva da cerca de 0"],
     "notas": "La función arma diez intervalos con los deciles de la referencia, de modo que cada uno tiene el 10 por ciento de los datos de entrenamiento, y abre los extremos para que entren valores fuera de rango. Calcula las proporciones en cada intervalo y aplica la fórmula del PSI; el clip evita el logaritmo de cero en intervalos vacíos. Simulamos la antigüedad del entrenamiento con media de 40 meses y la de esta semana con media de 28, porque llegan más clientes nuevos. Como control, una muestra de la misma distribución que la referencia."},

    {"tipo": "metricas", "titulo": "Resultado del monitor", "imagen": "busqueda",
     "subtitulo": "Antigüedad del cliente: entrenamiento contra esta semana",
     "items": [
         {"valor": "0,263", "etiqueta": "PSI: deriva grande, mayor que 0,25"},
         {"valor": "0,204", "etiqueta": "Estadístico KS, con p-valor menor que 0,001"},
         {"valor": "0,008", "etiqueta": "PSI de control, sin deriva: estable"},
     ],
     "nota": "Una alerta dispara una revisión; no conviene reentrenar a ciegas.",
     "notas": "El PSI de la antigüedad da 0,263, por encima del umbral de 0,25, y la prueba KS da un estadístico de 0,204 con un p-valor del orden de 10 a la menos 31. Con muestras grandes, KS rechaza casi cualquier diferencia, por eso conviene mirar también el tamaño del efecto, que es lo que mide el PSI. El control, sin deriva, da 0,008. Ante la alerta, el equipo revisa si el cambio es real, por ejemplo una campaña que trajo clientes nuevos, o un error en los datos, y recién después decide si reentrenar."},

    {"tipo": "codigo", "titulo": "Pruebas del contrato",
     "subtitulo": "La API se prueba sin levantar un servidor",
     "archivo": "tests/test_api.py",
     "codigo": """from fastapi.testclient import TestClient
from main import app

cliente = TestClient(app)
RECLAMO = {"tipo": "corte", "plan": "hogar", "zona": "sur",
           "antiguedad_meses": 14, "reclamos_previos": 3,
           "red_degradada": 1}

def test_respuesta_cumple_el_contrato():
    r = cliente.post("/predict", json=RECLAMO)
    assert r.status_code == 200
    assert set(r.json()) == {"urgente", "probabilidad"}
    assert 0 <= r.json()["probabilidad"] <= 1

def test_tipo_invalido_devuelve_422():
    r = cliente.post("/predict", json={**RECLAMO, "tipo": "otro"})
    assert r.status_code == 422

def test_antiguedad_negativa_devuelve_422():
    r = cliente.post("/predict", json={**RECLAMO, "antiguedad_meses": -1})
    assert r.status_code == 422""",
     "explicacion": ["Un reclamo válido de ejemplo", "La salida tiene exactamente dos campos",
                     "La probabilidad está entre 0 y 1", "Entradas inválidas dan 422",
                     "Correr: python -m pytest -q"],
     "notas": "La primera prueba verifica el contrato de salida: código 200, exactamente los campos urgente y probabilidad, y una probabilidad válida. Las otras dos verifican que la validación funcione: un tipo desconocido y una antigüedad negativa deben dar 422. Si alguien cambia el modelo de Pydantic y rompe el contrato, estas pruebas fallan antes de llegar a producción. Las tres pasan con la API que armamos en la primera parte del laboratorio."},

    {"tipo": "codigo", "titulo": "El workflow de CI",
     "subtitulo": "GitHub Actions corre las pruebas en cada push y pull request",
     "archivo": ".github/workflows/ci.yml",
     "codigo": """name: ci
on: [push, pull_request]

jobs:
  pruebas:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - name: Instalar dependencias
        run: pip install -r requirements.txt
      - name: Obtener el modelo
        run: python entrenar.py  # o dvc pull con un secreto
      - name: Pruebas
        run: python -m pytest -q
      - name: Construir la imagen
        run: docker build -t conecta-api:${{ github.sha }} .""",
     "explicacion": ["Se dispara en push y pull request", "Máquina limpia en cada corrida",
                     "Mismo Python que la imagen", "Si una prueba falla, se corta",
                     "La imagen lleva el commit como etiqueta"],
     "notas": "El workflow se activa con cada push y cada pull request. GitHub levanta una máquina limpia con Ubuntu, descarga el repositorio, instala Python 3.12 y las dependencias. Como el modelo no está en Git, hay que obtenerlo: acá lo entrenamos con entrenar.py, el script de la primera parte del laboratorio, y en el TP lo pueden bajar con dvc pull usando un secreto del repositorio. Después corren las pruebas y, si pasan, se construye la imagen etiquetada con el hash del commit. El resultado se ve en la pestaña Actions y en cada pull request."},

    {"tipo": "codigo", "titulo": "Registrar cada pedido",
     "subtitulo": "Logs estructurados en JSON y un endpoint con las métricas del servicio",
     "archivo": "main.py (agregado)",
     "codigo": """import json, logging, time, uuid
from collections import deque
from fastapi import Request

VERSION = "prioridad-v1"
logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("conecta")
estado = {"pedidos": 0, "errores": 0, "lat": deque(maxlen=1000)}

@app.middleware("http")
async def registrar(request: Request, call_next):
    t0 = time.perf_counter()
    resp = await call_next(request)
    ms = (time.perf_counter() - t0) * 1000
    estado["pedidos"] += 1
    estado["errores"] += int(resp.status_code >= 400)
    estado["lat"].append(ms)
    log.info(json.dumps({"id": str(uuid.uuid4()), "ruta": request.url.path,
                         "estado": resp.status_code, "ms": round(ms, 1),
                         "modelo": VERSION}))
    return resp

@app.get("/metrics")
def metricas() -> dict:
    lat = sorted(estado["lat"]) or [0.0]
    return {"pedidos": estado["pedidos"], "errores": estado["errores"],
            "p95_ms": round(lat[int(0.95 * (len(lat) - 1))], 1)}""",
     "explicacion": ["Una línea JSON por pedido", "La versión del modelo en cada registro",
                     "Latencia, errores y volumen", "En producción: Prometheus"],
     "notas": "Se agrega al final de main.py. El middleware envuelve cada pedido: mide la latencia, cuenta los errores y "
              "escribe una línea JSON con un identificador, la ruta, el código de respuesta, la duración y la versión "
              "del modelo. Una línea JSON por evento se puede buscar y agregar con cualquier herramienta de logs. El "
              "endpoint /metrics devuelve el volumen, los errores y el percentil 95 de la latencia de los últimos mil "
              "pedidos. En producción se usa la librería de Prometheus, que expone las mismas métricas en su formato. "
              "Para el TP, además, registren cada predicción con sus entradas y su probabilidad: es la base del "
              "monitoreo de deriva y del registro de decisiones de la Entrega 4."},

    {"tipo": "codigo", "titulo": "Versionar los datos con DVC",
     "subtitulo": "Git guarda un puntero chico; los datos van a un almacenamiento aparte",
     "archivo": "Terminal",
     "codigo": """pip install dvc
dvc init                                  # crea .dvc/ en el repositorio
dvc remote add -d almacen /srv/dvc-conecta  # o s3://, gs://, ssh://
dvc add data/reclamos.csv                 # crea data/reclamos.csv.dvc
git add data/reclamos.csv.dvc data/.gitignore .dvc/config
git commit -m "Datos de entrenamiento, versión 1"
dvc push                                  # sube los datos al remoto

# En otra máquina o en el CI
git clone <repositorio> && cd conecta
dvc pull                                  # baja la versión que pide el commit""",
     "explicacion": ["El .dvc guarda el hash del archivo", "Cada commit fija una versión de los datos",
                     "dvc pull reconstruye los datos", "El remoto puede ser una carpeta"],
     "notas": "DVC versiona archivos grandes sin meterlos en Git. dvc add calcula el hash del archivo, lo guarda en un "
              "archivo .dvc chico que sí va a Git y agrega el original al .gitignore. dvc push sube el contenido al "
              "remoto, que puede ser una carpeta compartida, un bucket o un servidor por SSH. Cualquiera que clone el "
              "repositorio y haga dvc pull obtiene exactamente los datos de ese commit. Así, junto con el registro de "
              "modelos de MLflow, sabemos con qué datos y con qué código se entrenó el modelo que está sirviendo: es lo "
              "que pide el criterio de versionado de la Entrega 3."},

    {"tipo": "tarjetas", "titulo": "Lo que viene",
     "subtitulo": "El parcial la semana próxima y la Entrega 3 en la semana 11",
     "tarjetas": [
         {"titulo": "Semana 10: parcial", "items": ["Unidades 1 a 4, dos horas",
                                                   "Hoja de fórmulas propia",
                                                   "Aprueba con 60 de 100"]},
         {"titulo": "Semana 11: Entrega 3", "items": ["API en Docker con contrato",
                                                     "Pruebas, CI y versionado",
                                                     "Logs y métricas del servicio"]},
     ],
     "imagen": "equipo_bandera",
     "alto": 2.4,
     "notas": "La semana que viene es el repaso integrador y el parcial: individual, escrito, de dos horas, sobre las unidades 1 a 4, con una hoja de fórmulas propia. Tiene cuatro ejercicios: diseño del sistema, conocimiento y razonamiento, aprendizaje automático aplicado y puesta en producción. Para practicar, en el aula virtual está el parcial de práctica resuelto: háganlo en dos horas antes de mirar la resolución. Repasen la fuga de datos, la elección entre modelos con validación cruzada, los patrones de despliegue, el contrato de una API y qué monitorear. La Entrega 3 es en la semana 8 y suma lo de estas dos clases: servicio en Docker, contrato validado, pruebas automáticas, CI, datos y modelos versionados, registros y métricas."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Todas las variables tienen PSI < 0,05, pero el AUC cae de 0,78 a 0,65. ¿Qué pasa?",
     "imagen": "pregunta",
     "opciones": ["Deriva de datos grande", "Deriva de concepto: cambió la relación con la etiqueta",
                  "La API devuelve errores 422", "Nada: es variación normal"],
     "correcta": 1,
     "notas": "Un PSI bajo indica que las entradas no cambiaron, así que no es deriva de datos. Si el desempeño cae igual, cambió la relación entre las entradas y la etiqueta: es deriva de concepto, como el nuevo SLA del plan pro. Los errores 422 no afectan el AUC de las predicciones que sí se hicieron. Una caída de 13 puntos de AUC no es variación normal: hay que investigar y probablemente reentrenar con etiquetas recientes."},

    {"tipo": "cierre", "detalle": "Repaso integrador y parcial: unidades 1 a 4",
     "notas": "La próxima clase hacemos un repaso integrador con consultas del TP y tomamos el parcial sobre las unidades 1 a 4. Traigan su hoja de fórmulas. Después del parcial empieza la unidad 5, sobre automatización de decisiones, junto con la Entrega 3."},
]
