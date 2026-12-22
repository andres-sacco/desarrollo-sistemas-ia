"""Cronograma de la cursada: qué presentación se arma en cada semana.

La cursada 2027 tiene 16 semanas (del 8 de marzo al 25 de junio). Los módulos de contenido/sNN.py
conservan la numeración del diseño original de 18 semanas, y de ellos salen también los laboratorios
(extraer_laboratorios.py). Este archivo los ordena en semanas:

- una semana con un solo módulo usa sus diapositivas tal cual, con el número de semana nuevo;
- una semana que junta dos módulos toma una selección de las diapositivas de cada uno, por título,
  y agrega una portada, una agenda, el laboratorio integrado y un cierre propios;
- las semanas 15 (sin clase fija) y 16 (recuperatorio) no tienen presentación.

Para cambiar una diapositiva compartida, editá el módulo. Para cambiar qué entra en una semana
combinada, editá la función de esa semana.
"""
import copy
import importlib.util
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))

# Semana de la cursada en la que se usa cada módulo (para notebooks y laboratorios).
MODULO_A_SEMANA = {
    "s01": 1, "s02": 1, "s03": 2, "s04": 3, "s05": 4, "s06": 5, "s07": 5, "s08": 6, "s09": 6,
    "s10": 7, "s11": 8, "s12": 9, "s13": 10, "s14": 11, "s15": 12, "s16": 12, "s17": 13, "s18": 14,
}


def modulo(nombre):
    spec = importlib.util.spec_from_file_location(nombre, os.path.join(BASE, "contenido", nombre + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def tomar(mod, *titulos):
    """Copia las diapositivas del módulo con esos títulos, en el orden pedido."""
    salida = []
    for t in titulos:
        hallados = [d for d in mod.DIAPOSITIVAS if d.get("titulo") == t]
        if len(hallados) != 1:
            raise KeyError(f"{mod.ARCHIVO}: se esperaba una diapositiva titulada {t!r} y hay {len(hallados)}")
        salida.append(copy.deepcopy(hallados[0]))
    return salida


def preguntas(mod, *numeros):
    return [copy.deepcopy(d) for d in mod.DIAPOSITIVAS if d["tipo"] == "pregunta" and d["numero"] in numeros]


def con(diapositiva, **cambios):
    d = copy.deepcopy(diapositiva)
    d.update(cambios)
    return d


def renumerar(diapositivas):
    n = 0
    for d in diapositivas:
        if d["tipo"] == "pregunta":
            n += 1
            d["numero"] = n
    return diapositivas


def simple(semana, nombre, archivo=None):
    mod = modulo(nombre)
    return archivo or re.sub(r"^DSIA_S\d\d", f"DSIA_S{semana:02d}", mod.ARCHIVO), copy.deepcopy(mod.DIAPOSITIVAS)


# ---------------------------------------------------------------------------------------------
# Semana 1: módulos 1 y 2
# ---------------------------------------------------------------------------------------------

def semana_01():
    a, b = modulo("s01"), modulo("s02")
    d = [
        {"tipo": "portada", "titulo": "Sistemas inteligentes, ciclo de vida y definición del problema",
         "notas": "Bienvenida a la materia. Esta primera clase es intensa: vemos qué es un sistema inteligente y qué ciclo de vida sigue un proyecto de IA, y "
                  "después cómo definir el problema, sus requisitos, sus métricas y sus riesgos. Es todo lo que necesitan para la Entrega 1. En el "
                  "laboratorio dejamos listo el entorno de trabajo y calculamos las primeras métricas del caso Conecta."},
        *tomar(a, "¿Qué vamos a construir?", "¿Cómo se organiza la materia?", "¿Cómo se aprueba?",
               "¿Qué es un sistema inteligente?", "Tipos de agentes", "Propiedades del entorno", "CRISP-DM",
               "Ciclo de MLOps", "Deuda técnica en ML", "Caso del curso: Conecta"),
        *tomar(b, "¿Qué problema resolvemos?", "¿Conviene usar IA?", "Requisitos de Conecta", "Métricas encadenadas",
               "La accuracy engaña", "El modelo C4", "C4 nivel 2 en Conecta", "Un ADR de Conecta", "Sesgos y privacidad",
               "AI Act: niveles de riesgo"),
        {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Setup del entorno y métricas del caso Conecta",
         "notas": "Pasamos a la parte práctica. Formen los grupos del trabajo práctico: el laboratorio de hoy es la base del repositorio de cada grupo."},
        {"tipo": "laboratorio", "titulo": "Laboratorio",
         "subtitulo": "Del entorno de trabajo a las primeras métricas de Conecta",
         "imagen": "computadora",
         "objetivo": "Tener un repositorio reproducible y calcular métricas de negocio y técnicas para Conecta sobre datos simulados.",
         "pasos": ["Crear el entorno virtual y fijar dependencias",
                   "Crear el repositorio del grupo con la estructura estándar",
                   "Calcular resolución media y reclamos repetidos",
                   "Comparar accuracy y recall de una regla simple",
                   "Repetir el análisis con el dominio del grupo"],
         "herramientas": ["Python", "Git", "pandas", "scikit-learn"],
         "notas": "El laboratorio tiene dos partes. En la primera, cualquiera tiene que poder clonar el repositorio y correr el proyecto con dos comandos: "
                  "es el criterio de funcionamiento de todas las entregas. En la segunda convertimos la definición de Conecta en métricas que se pueden "
                  "calcular. La parte más importante es repetir el ejercicio con el dominio que eligieron, porque va directo a la Entrega 1. Si no "
                  "terminan en clase, completen la segunda parte en casa."},
        *tomar(a, "Estructura del proyecto"),
        *tomar(b, "Métricas de negocio", "Métricas técnicas"),
        con(tomar(b, "Entrega 1 del TP")[0],
            notas="La Entrega 1 vence el día anterior a la clase de la semana 3. Es un informe de 4 a 6 páginas con el problema, los requisitos, las "
                  "métricas de negocio y técnicas, los datos disponibles, la arquitectura con diagrama C4 y los riesgos éticos. El repositorio tiene que "
                  "estar creado y con commits de todos los integrantes. En esta entrega también aprobamos el dominio de cada grupo, así que elijan uno "
                  "con datos públicos accesibles."),
        *preguntas(a, 1), *preguntas(b, 1, 2),
        {"tipo": "cierre", "detalle": "Representación del conocimiento: lógica, reglas, ontologías y sistemas expertos",
         "notas": "La próxima clase empezamos la unidad 2. Vamos a ver cómo representar conocimiento explícito con lógica, reglas y ontologías, y vamos "
                  "a programar un motor de reglas para Conecta. Recuerden que la Entrega 1 vence antes de la clase de la semana 3."},
    ]
    return "DSIA_S01_Sistemas_inteligentes_problema_y_metricas", renumerar(d)


# ---------------------------------------------------------------------------------------------
# Semana 5: módulos 6 y 7
# ---------------------------------------------------------------------------------------------

def semana_05():
    a, b = modulo("s06"), modulo("s07")
    d = [
        {"tipo": "portada", "titulo": "Pipelines, selección de modelos y experimentos",
         "notas": "Hoy recorremos toda la unidad 3 en una clase. Primero cómo armar un pipeline de datos sin fuga, que es el error más caro y más "
                  "frecuente en proyectos reales. Después cómo elegir el modelo y sus hiperparámetros, y cómo dejar los experimentos registrados para "
                  "que cualquiera pueda reproducirlos. Todo lo de hoy entra en la Entrega 2, que vence la semana que viene."},
        {"tipo": "letras", "titulo": "¿Qué vamos a ver hoy?",
         "subtitulo": "Del pipeline sin fuga a un modelo elegido y registrado",
         "imagen": "tableros",
         "items": [{"letra": "P", "titulo": "Pipelines", "texto": "Sesgo y varianza, transformaciones y fuga de datos"},
                   {"letra": "C", "titulo": "Características", "texto": "Construir y seleccionar variables"},
                   {"letra": "M", "titulo": "Modelos", "texto": "Ensambles, búsqueda de hiperparámetros y deep learning"},
                   {"letra": "R", "titulo": "Reproducibilidad", "texto": "Semillas, entornos y MLflow"}],
         "notas": "La clase tiene cuatro bloques. Los dos primeros son de la preparación de los datos: cómo validar de forma honesta y cómo construir "
                  "buenas variables. Los dos últimos son de la elección del modelo: qué familia usar, cómo buscar hiperparámetros sin hacer trampa con "
                  "la validación, cuándo conviene un modelo fundacional y cómo registrar todo. Usamos todo el tiempo el modelo de prioridad de "
                  "Conecta, que recibe un reclamo y predice si es urgente."},
        *tomar(a, "Sesgo y varianza", "¿Cómo se diagnostica?", "Un pipeline de datos", "¿Qué es la fuga de datos?",
               "Fugas típicas en Conecta", "Pipeline y ColumnTransformer", "Validación temporal", "Ingeniería de características"),
        *tomar(b, "Árboles y ensambles", "Bagging y boosting", "Tres formas de buscar", "Redes neuronales", "Transfer learning",
               "Modelos fundacionales por API", "Reproducibilidad", "Cómo se organiza MLflow"),
        {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Pipeline sin fuga y experimentos con MLflow",
         "notas": "Pasamos a la parte práctica. Primero medimos cuánto engaña una fuga; después registramos los modelos candidatos en MLflow."},
        {"tipo": "laboratorio", "titulo": "Laboratorio",
         "subtitulo": "Del pipeline de Conecta a cuatro modelos comparados en MLflow",
         "imagen": "computadora",
         "objetivo": "Validar un pipeline sin fuga, medir el efecto de una fuga y comparar cuatro modelos registrados en MLflow.",
         "pasos": ["Armar el ColumnTransformer y validarlo con cross_val_score",
                   "Repetir con dos fugas a propósito y comparar el AUC",
                   "Pasar el preprocesador a conecta.py, sin la validación final",
                   "Registrar la referencia y tres candidatos en MLflow",
                   "Comparar los runs en mlflow ui y registrar el mejor"],
         "herramientas": ["pandas", "scikit-learn", "MLflow"],
         "notas": "Trabajamos con datos sintéticos para que todos tengan los mismos números; en el TP cada grupo lo aplica a sus datos. La primera parte "
                  "no busca el mejor modelo sino un procedimiento de validación honesto: antes de correr las dos versiones con fuga, pidan que apuesten "
                  "cuál infla más el AUC. En la segunda parte reutilizamos datos.py y el preprocesador en un módulo conecta.py. El modelo de referencia "
                  "es un DummyClassifier: cualquier candidato que no le gane claramente no sirve. Si no llegan a registrar los cuatro modelos, "
                  "termínenlo en casa: es lo que pide la Entrega 2 sobre sus datos."},
        *tomar(a, "Datos de reclamos", "Pipeline sin fuga", "La versión con fuga", "¿Cuánto engaña la fuga?"),
        *tomar(b, "Los candidatos", "Un run por candidato"),
        con(tomar(b, "Entrega 2: semana que viene")[0],
            notas="La Entrega 2 vale el 20 por ciento del TP y cubre las unidades 2 y 3: la base de conocimiento o la red bayesiana, el pipeline sin "
                  "fuga, un modelo de referencia, al menos tres candidatos comparados en MLflow y un informe corto. El repositorio tiene que permitir "
                  "reproducir los runs: requirements fijado, semillas y un README que diga qué comando correr. En el informe expliquen, variable por "
                  "variable, por qué está disponible al predecir, y por qué eligieron el modelo con la media y el desvío de la validación, no solo con "
                  "el mejor número. Vence el día anterior a la próxima clase."),
        *preguntas(a, 1), *preguntas(b, 1),
        {"tipo": "cierre", "detalle": "Despliegue, modelos como servicio y MLOps",
         "notas": "La próxima clase recorremos toda la unidad 4: llevamos el modelo elegido a producción como una API dentro de un contenedor Docker, y "
                  "vemos cómo versionarlo, probarlo, monitorearlo y reentrenarlo. Traigan Docker instalado y el modelo de hoy guardado. Es la última "
                  "clase antes del parcial 1."},
    ]
    return "DSIA_S05_Pipelines_seleccion_de_modelos_y_experimentos", renumerar(d)


# ---------------------------------------------------------------------------------------------
# Semana 6: módulos 8 y 9
# ---------------------------------------------------------------------------------------------

def semana_06():
    a, b = modulo("s08"), modulo("s09")
    d = [
        {"tipo": "portada", "titulo": "Despliegue, modelos como servicio y MLOps",
         "notas": "Hoy recorremos toda la unidad 4 en una clase: llevamos el modelo de prioridad de Conecta a producción y vemos cómo operarlo. Es la "
                  "última clase antes del parcial 1, y todo lo de hoy entra en el ejercicio 4 del parcial y en la Entrega 3."},
        {"tipo": "pasos", "titulo": "Del modelo al servicio operado",
         "subtitulo": "El recorrido de la clase de hoy",
         "pasos": [{"titulo": "Patrón", "texto": "Lote, tiempo real, streaming o edge"},
                   {"titulo": "Servicio", "texto": "Modelo serializado, contrato y API"},
                   {"titulo": "Contenedor", "texto": "Docker y, a escala, Kubernetes"},
                   {"titulo": "Versionar", "texto": "Datos, modelos, pruebas y CI/CD"},
                   {"titulo": "Monitorear", "texto": "Servicio, datos y deriva"},
                   {"titulo": "Reaccionar", "texto": "Reentrenar, canary y sombra"}],
         "nota": "Al final de la clase, el modelo responde desde un contenedor y un monitor avisa si los datos cambian.",
         "imagen": "salto",
         "alto": 1.3,
         "notas": "Este es el recorrido. La primera mitad es poner el modelo en producción: decidir cuándo se necesitan las predicciones, guardar el "
                  "pipeline entrenado, definir qué recibe y qué devuelve el servicio y empaquetarlo en un contenedor. La segunda mitad es operarlo: "
                  "versionar todo lo que hace falta para reconstruir una predicción, probar y desplegar de forma automática, monitorear y decidir "
                  "cuándo reentrenar."},
        *tomar(a, "Cuatro patrones de despliegue", "¿Cómo elegir el patrón?", "Conecta combina patrones", "Serializar el modelo",
               "Una API de predicción", "El contrato de la API", "Docker"),
        *tomar(b, "¿Qué se versiona?", "Registro de modelos", "Tres tipos de pruebas", "CI/CD para ML", "¿Qué monitorear?",
               "Deriva de datos con PSI", "Datos o concepto", "Etiquetas tardías y sesgadas", "¿Cuándo reentrenar?", "Canary y sombra"),
        {"tipo": "separador", "titulo": "Laboratorio", "detalle": "API con FastAPI y Docker, monitoreo y CI",
         "notas": "Pasamos a la parte práctica. Primero servimos el modelo desde un contenedor; después le sumamos un monitor de deriva y pruebas "
                  "automáticas."},
        {"tipo": "laboratorio", "titulo": "Laboratorio",
         "subtitulo": "Servimos el modelo de Conecta y lo dejamos listo para operar",
         "imagen": "codigo",
         "objetivo": "Exponer el pipeline como una API en Docker, detectar deriva y correr las pruebas en cada push.",
         "pasos": ["Guardar el pipeline y escribir el contrato y main.py",
                   "Probar en local con uvicorn y empaquetar en Docker",
                   "Calcular PSI y KS de la antigüedad",
                   "Probar el contrato con pytest y crear el workflow de CI",
                   "En casa: registrar cada pedido y versionar los datos con DVC"],
         "herramientas": ["FastAPI", "Docker", "pytest", "DVC"],
         "notas": "Usamos el pipeline elegido la clase pasada; si no lo tienen, entrenen la regresión logística sobre el preprocesador y guárdenla con "
                  "joblib.dump. Primero prueben la API sin Docker con uvicorn y abran localhost 8000 barra docs; recién cuando funciona, la empaquetan. "
                  "En requirements.txt fijen la misma versión de scikit-learn con la que guardaron el modelo. La segunda parte suma el monitor de "
                  "deriva y las pruebas con TestClient, que llaman a la API sin levantar un servidor. Los registros en JSON, el endpoint de métricas y "
                  "DVC quedan para completar en casa: el código está en las diapositivas y es parte de la Entrega 3."},
        *tomar(a, "El contrato", "La API", "Antes de empaquetar", "Al contenedor"),
        *tomar(b, "Monitor de deriva", "Resultado del monitor", "Pruebas del contrato", "El workflow de CI", "Registrar cada pedido",
               "Versionar los datos con DVC"),
        {"tipo": "tarjetas", "titulo": "Lo que viene",
         "subtitulo": "El parcial 1 la semana próxima y la Entrega 3 en la semana 8",
         "tarjetas": [{"titulo": "Semana 7: parcial 1", "items": ["Unidades 1 a 4, dos horas", "Hoja de fórmulas propia", "Aprueba con 60 de 100"]},
                      {"titulo": "Semana 8: Entrega 3", "items": ["API en Docker con contrato", "Pruebas, CI y versionado", "Logs y métricas del servicio"]}],
         "imagen": "equipo_bandera",
         "alto": 2.4,
         "notas": "La semana que viene es el repaso integrador y el parcial 1: individual, escrito, de dos horas, sobre las unidades 1 a 4, con una hoja "
                  "de fórmulas propia. Tiene cuatro ejercicios: diseño del sistema, conocimiento y razonamiento, aprendizaje automático aplicado y "
                  "puesta en producción. Para practicar, en el aula virtual está el parcial de práctica resuelto: háganlo en dos horas antes de mirar "
                  "la resolución. La Entrega 3 vence antes de la clase de la semana 8 y suma lo de hoy: servicio en Docker, contrato validado, "
                  "pruebas automáticas, CI, datos y modelos versionados, registros y métricas."},
        *preguntas(a, 1), *preguntas(b, 1),
        {"tipo": "cierre", "detalle": "Repaso integrador y parcial 1: unidades 1 a 4",
         "notas": "La próxima clase hacemos un repaso integrador con un quiz y tomamos el parcial 1 sobre las unidades 1 a 4. Traigan su hoja de "
                  "fórmulas y las dudas del parcial de práctica."},
    ]
    return "DSIA_S06_Despliegue_MLOps_y_monitoreo", renumerar(d)


# ---------------------------------------------------------------------------------------------
# Semana 12: módulos 15 y 16
# ---------------------------------------------------------------------------------------------

def semana_12():
    a, b = modulo("s15"), modulo("s16")
    d = [
        {"tipo": "portada", "titulo": "Sistemas adaptativos: deriva, AutoML y MAPE-K",
         "notas": "Hoy recorremos toda la unidad 7 en una clase. Primero cómo se da cuenta un sistema de que el mundo cambió: aprendizaje online y "
                  "detección de deriva. Después qué hace con eso: buscar solo un modelo mejor, actuar con agentes y organizar todo en un lazo "
                  "controlado. El hilo de la clase es que cada grado de autonomía necesita un control equivalente. Ayer venció la Entrega 4."},
        {"tipo": "letras", "titulo": "Agenda de hoy",
         "subtitulo": "Cuando los datos cambian, el sistema tiene que darse cuenta y ajustarse con control",
         "imagen": "caminos",
         "items": [{"letra": "A", "titulo": "Sistemas adaptativos", "texto": "Lazos de retroalimentación y sus riesgos"},
                   {"letra": "O", "titulo": "Aprendizaje online", "texto": "Incremental, online y árboles de Hoeffding"},
                   {"letra": "D", "titulo": "Deriva de concepto", "texto": "Tipos, detectores y ventanas deslizantes"},
                   {"letra": "K", "titulo": "AutoML, agentes y MAPE-K", "texto": "Autoajuste con controles"}],
         "notas": "La clase tiene cuatro bloques de teoría y un laboratorio con dos partes. El caso es la tormenta que cambia de golpe el patrón de "
                  "reclamos de Conecta: primero la detectamos y después cerramos el lazo que reentrena el modelo solo si conviene."},
        *tomar(a, "Lazo de retroalimentación", "Riesgos de adaptarse solo", "Lote, incremental u online", "Árboles de Hoeffding",
               "Tipos de deriva", "Detectores de deriva", "Ventanas deslizantes", "La tormenta en Conecta"),
        *tomar(b, "¿Qué automatiza AutoML?", "Optuna paso a paso", "Agentes autónomos", "Un agente en Conecta", "Riesgos y controles",
               "Arquitectura MAPE-K", "MAPE-K en Conecta", "Autoajuste con control"),
        {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Detector de deriva con river y lazo MAPE-K",
         "notas": "Pasamos a la parte práctica. Primero detectamos la tormenta en el flujo de reclamos; después cerramos el lazo de autoajuste."},
        {"tipo": "laboratorio", "titulo": "Laboratorio",
         "subtitulo": "Detectamos la tormenta y cerramos el lazo de autoajuste",
         "imagen": "computadora",
         "objetivo": "Detectar una deriva abrupta con ADWIN e implementar un lazo MAPE-K que reentrena con Optuna solo si conviene.",
         "pasos": ["Simular el flujo de reclamos con una tormenta",
                   "Evaluación prequential de un árbol de Hoeffding con ADWIN",
                   "Monitor y análisis: síntoma si la ROC-AUC baja de 0,75",
                   "Plan: buscar un candidato con Optuna",
                   "Ejecución: publicar solo si supera al actual"],
         "herramientas": ["river", "Optuna", "scikit-learn"],
         "notas": "Los datos son simulados para saber exactamente cuándo ocurre la deriva y medir el retraso del detector: antes de la tormenta, un "
                  "reclamo es urgente sobre todo si el cliente tiene tres o más reclamos previos; después, si es de zona rural. En la primera parte "
                  "comparamos un árbol que sigue aprendiendo sin reaccionar con otro que se reinicia cuando ADWIN detecta la deriva. La segunda parte "
                  "tiene tres archivos: mapek.py con la base de conocimiento, el monitor y el analizador; plan.py con el planificador y el ejecutor; y "
                  "lazo.py, que los une. En el TP reemplazan la simulación por sus datos y su modelo. Es la base de la Entrega 5."},
        *tomar(a, "Flujo con deriva simulada", "Prequential con ADWIN", "Resultado del laboratorio"),
        *tomar(b, "El lazo completo", "Qué imprime el lazo", "K, monitor y análisis", "Planificar y ejecutar"),
        con(tomar(b, "Entrega 5: semana 17")[0], titulo="Entrega 5: semana que viene",
            notas="La Entrega 5 cierra el trabajo práctico y vence antes de la próxima clase. Tiene que haber detección de deriva sobre datos simulados, "
                  "con el momento del cambio conocido para poder medir cuánto tarda el detector, y un ciclo de reentrenamiento o autoajuste que siga "
                  "MAPE-K. Cada grupo tiene que pensar qué deriva es realista en su dominio y qué señal vigilar: el error si tienen etiquetas rápidas, "
                  "o la distribución de las variables o de las predicciones si las etiquetas tardan. El informe final cubre todo el sistema, desde la "
                  "propuesta hasta la adaptación. La defensa oral dura 15 minutos con una demostración, y cada integrante responde preguntas "
                  "individuales sobre cualquier parte del sistema."),
        *preguntas(a, 1, 2), *preguntas(b, 1),
        {"tipo": "cierre", "detalle": "Cierre de la cursada y defensa oral del TP",
         "notas": "La próxima clase es el cierre: repasamos el recorrido completo y cada grupo defiende su trabajo práctico en 15 minutos, con preguntas "
                  "individuales. Traigan el sistema funcionando desde cero con el README. La semana siguiente es el parcial 2, sobre las unidades 5 a 7. Hoy "
                  "publicamos el cuestionario de práctica de la unidad 7, sin nota, y la resolución del de la unidad 6."},
    ]
    return "DSIA_S12_Deriva_AutoML_y_MAPE-K", renumerar(d)


SEMANAS = {
    1: semana_01,
    2: lambda: simple(2, "s03"),
    3: lambda: simple(3, "s04"),
    4: lambda: simple(4, "s05"),
    5: semana_05,
    6: semana_06,
    7: lambda: simple(7, "s10", "DSIA_S07_Repaso_integrador_y_parcial_1"),
    8: lambda: simple(8, "s11"),
    9: lambda: simple(9, "s12"),
    10: lambda: simple(10, "s13"),
    11: lambda: simple(11, "s14"),
    12: semana_12,
    13: lambda: simple(13, "s17"),
    14: lambda: simple(14, "s18", "DSIA_S14_Repaso_integrador_y_parcial_2"),
}
