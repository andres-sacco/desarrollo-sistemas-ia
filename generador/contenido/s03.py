ARCHIVO = "DSIA_S03_Representacion_del_conocimiento"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Representación del conocimiento y sistemas expertos",
     "notas": "Empezamos la unidad 2, sistemas basados en conocimiento. Hoy vemos cómo escribir conocimiento de forma "
              "que una máquina pueda razonar con él: lógica, reglas, marcos, redes semánticas y ontologías. Después "
              "armamos la arquitectura de un sistema experto y razonamos paso a paso con las reglas de Conecta. "
              "En el laboratorio programamos nuestro propio motor de reglas."},

    {"tipo": "tarjetas", "titulo": "Agenda de hoy",
     "subtitulo": "Del conocimiento escrito al razonamiento automático",
     "tarjetas": [
         {"titulo": "Representar", "items": ["Lógica proposicional y de primer orden",
                                             "Reglas, marcos, redes y ontologías"]},
         {"titulo": "Razonar", "items": ["Arquitectura de un sistema experto",
                                         "Encadenamiento hacia adelante y atrás"]},
         {"titulo": "Explicar", "items": ["Cómo y por qué de cada conclusión",
                                          "Adquisición del conocimiento"]},
     ],
     "nota": "Hoy vence la Entrega 1: subí el informe y el enlace al repositorio.",
     "imagen": "calendario",
     "notas": "Recuerden que hoy se entrega la Entrega 1 del trabajo práctico: el informe de 4 a 6 páginas y el "
              "repositorio. La clase tiene tres partes. Primero, cómo representar conocimiento. Segundo, cómo razonar "
              "con él usando un motor de inferencia. Tercero, cómo explicar las conclusiones y de dónde sacamos el "
              "conocimiento."},

    {"tipo": "cajas", "titulo": "¿Por qué conocimiento?",
     "subtitulo": "No todo se aprende de los datos: a veces el conocimiento ya está escrito",
     "cajas": [
         {"titulo": "Conviene cuando", "items": ["Hay normas o políticas escritas",
                                                "Faltan datos etiquetados",
                                                "Hay que explicar cada decisión",
                                                "El experto sabe más que los datos"]},
         {"titulo": "Sus límites", "items": ["Mantener muchas reglas es costoso",
                                            "Maneja mal la incertidumbre"]},
     ],
     "imagen": "cerebro",
     "notas": "En Conecta hay conocimiento que nadie tiene que aprender de los datos: si hay un corte masivo en un nodo, "
              "no se manda un técnico a cada domicilio. Esa política está escrita y se puede codificar tal cual. "
              "Las reglas también se explican solas, algo valioso cuando un supervisor pregunta por qué un reclamo "
              "quedó con prioridad baja. Su límite es la incertidumbre, que es el tema de la próxima clase."},

    {"tipo": "tabla", "titulo": "Lógica proposicional",
     "subtitulo": "Proposiciones verdaderas o falsas, unidas con conectivos",
     "encabezados": ["Elemento", "Símbolo", "En Conecta"],
     "anchos": [2.6, 2.2, 7.1],
     "filas": [
         ["Proposición", "S, M, E", "S: sin servicio · M: módem funciona · E: falla externa"],
         ["Negación", "¬", "¬M: el módem no funciona"],
         ["Conjunción", "∧", "S ∧ M: sin servicio y con el módem funcionando"],
         ["Disyunción", "∨", "S ∨ L: sin servicio o con lentitud"],
         ["Implicación", "→", "S ∧ M → E: si pasan las dos, la falla es externa"],
         ["Modus ponens", "P, P → Q ⊢ Q", "Sabemos S ∧ M y la regla: deducimos E"],
     ],
     "notas": "La lógica proposicional trabaja con afirmaciones que son verdaderas o falsas, sin estructura interna. "
              "Con conectivos armamos fórmulas y con reglas de inferencia, como el modus ponens, deducimos fórmulas "
              "nuevas. Su problema es la escala: para Conecta necesitaríamos una proposición distinta por cada cliente, "
              "como Ana sin servicio, Luis sin servicio, y así con miles. Eso lo resuelve la lógica de primer orden."},

    {"tipo": "filas", "titulo": "Lógica de primer orden",
     "subtitulo": "Objetos, relaciones y cuantificadores: una regla vale para todos",
     "filas": [
         ["Constantes", "ana, barrio_norte, nodo_n12"],
         ["Predicados", "Cliente(x), ViveEn(x, z), CorteMasivo(z)"],
         ["Variables", "x, z: cualquier objeto del dominio"],
         ["Cuantificadores", "∀ para todo · ∃ existe al menos uno"],
         ["Regla", "∀x ∀z (ViveEn(x, z) ∧ CorteMasivo(z) → Afectado(x))"],
         ["Ventaja", "Una sola regla cubre a todos los clientes de todas las zonas"],
     ],
     "ancho_etiqueta": 2.5,
     "notas": "La lógica de primer orden agrega objetos y relaciones. La regla de la diapositiva dice: para todo cliente "
              "x y toda zona z, si x vive en z y hay un corte masivo en z, entonces x está afectado. Con el hecho "
              "ViveEn(ana, barrio_norte) y CorteMasivo(barrio_norte), deducimos Afectado(ana). Es más expresiva que la "
              "proposicional, pero la inferencia general es más costosa; por eso los sistemas prácticos usan "
              "subconjuntos, como las reglas de producción."},

    {"tipo": "letras", "titulo": "Otras representaciones",
     "subtitulo": "Formas más prácticas de escribir lo que sabe un experto",
     "imagen": "rompecabezas",
     "items": [
         {"letra": "R", "titulo": "Reglas de producción", "texto": "SI condiciones ENTONCES conclusión o acción"},
         {"letra": "M", "titulo": "Marcos", "texto": "Objetos con atributos, valores y valores por defecto"},
         {"letra": "S", "titulo": "Redes semánticas", "texto": "Conceptos como nodos, relaciones como arcos"},
         {"letra": "O", "titulo": "Ontologías", "texto": "Vocabulario formal y compartido de un dominio"},
     ],
     "notas": "Las reglas de producción son la forma más usada en sistemas expertos: SI el cliente está sin servicio y "
              "el módem funciona, ENTONCES la falla es externa. Los marcos agrupan los atributos de un objeto, como "
              "una ficha de reclamo con tipo, canal y estado. Las redes semánticas dibujan conceptos y relaciones, y "
              "las ontologías formalizan ese vocabulario para que varios sistemas lo compartan."},

    {"tipo": "diagrama", "titulo": "Una red semántica",
     "subtitulo": "Un reclamo de Conecta y lo que sabemos alrededor de él",
     "nodos": [
         {"id": "r", "texto": "Reclamo #9001", "x": 0.7, "y": 2.0, "w": 2.5, "h": 0.8, "estilo": "oscuro"},
         {"id": "t", "texto": "Reclamo técnico", "x": 5.15, "y": 2.0, "w": 2.5, "h": 0.8},
         {"id": "R", "texto": "Reclamo", "x": 9.6, "y": 2.0, "w": 2.5, "h": 0.8},
         {"id": "a", "texto": "Cliente Ana", "x": 0.7, "y": 3.85, "w": 2.5, "h": 0.8},
         {"id": "z", "texto": "Barrio Norte", "x": 5.15, "y": 3.85, "w": 2.5, "h": 0.8},
         {"id": "n", "texto": "Nodo N12", "x": 9.6, "y": 3.85, "w": 2.5, "h": 0.8},
         {"id": "i", "texto": "Corte masivo", "x": 9.6, "y": 5.45, "w": 2.5, "h": 0.8, "estilo": "negro"},
     ],
     "flechas": [["r", "t", "es un"], ["t", "R", "es un"], ["r", "a", "reportado por"], ["a", "z", "vive en"],
                 ["z", "n", "servido por"], ["n", "i", "tiene"]],
     "nota": "Marco del reclamo #9001: tipo = técnico · canal = app · estado = abierto",
     "notas": "Leemos la red siguiendo los arcos: el reclamo 9001 es un reclamo técnico, que es un reclamo; lo reportó "
              "Ana, que vive en Barrio Norte, servido por el nodo N12, que tiene un corte masivo. Los arcos es un "
              "permiten heredar propiedades: todo lo que vale para un reclamo vale para el 9001. La banda de abajo "
              "muestra el mismo reclamo como marco, con sus atributos. En la clase 5 esta red crece hasta ser un grafo "
              "de conocimiento."},

    {"tipo": "filas", "titulo": "Ontologías: RDF y OWL",
     "subtitulo": "Estándares del W3C para publicar y razonar sobre conocimiento",
     "filas": [
         ["RDF", "Todo se expresa como tripleta: sujeto, predicado, objeto"],
         ["Ejemplo", ":r9001 :reportadoPor :ana .   :ana :viveEn :barrioNorte ."],
         ["RDFS", "Clases y jerarquías: :ReclamoTecnico rdfs:subClassOf :Reclamo"],
         ["OWL", "Restricciones: propiedades funcionales, clases disjuntas, cardinalidad"],
         ["Razonador", "Deduce hechos implícitos y detecta contradicciones"],
         ["Para qué", "Un vocabulario común entre sistemas, equipos y empresas"],
     ],
     "ancho_etiqueta": 2.2,
     "notas": "RDF representa todo como tripletas, y cada recurso tiene un identificador único. RDFS agrega clases y "
              "subclases; OWL agrega restricciones más ricas, por ejemplo que un reclamo tiene exactamente un cliente o "
              "que un reclamo técnico no puede ser a la vez de facturación. Un razonador usa esas definiciones para "
              "deducir: si r9001 es un ReclamoTecnico, también es un Reclamo. Herramientas: Protégé para editar y "
              "rdflib u owlready2 en Python."},

    {"tipo": "diagrama", "titulo": "Un sistema experto",
     "subtitulo": "El conocimiento está separado del mecanismo que razona",
     "nodos": [
         {"id": "ing", "texto": "Ingeniero del conocimiento", "x": 0.7, "y": 2.3, "w": 2.4, "h": 1.1,
          "estilo": "oscuro"},
         {"id": "ex", "texto": "Experto del dominio", "x": 0.7, "y": 4.5, "w": 2.4, "h": 0.9, "estilo": "oscuro"},
         {"id": "marco", "texto": "Sistema experto", "x": 3.7, "y": 1.7, "w": 6.0, "h": 4.7, "estilo": "marco"},
         {"id": "bc", "texto": "Base de conocimiento (reglas)", "x": 4.0, "y": 2.3, "w": 2.5, "h": 1.1},
         {"id": "mt", "texto": "Memoria de trabajo (hechos)", "x": 6.9, "y": 2.3, "w": 2.5, "h": 1.1},
         {"id": "mi", "texto": "Motor de inferencia", "x": 4.0, "y": 3.9, "w": 5.4, "h": 0.9, "estilo": "negro"},
         {"id": "me", "texto": "Módulo de explicación", "x": 4.0, "y": 5.25, "w": 2.5, "h": 0.9,
          "estilo": "celeste"},
         {"id": "ui", "texto": "Interfaz", "x": 6.9, "y": 5.25, "w": 2.5, "h": 0.9, "estilo": "celeste"},
         {"id": "us", "texto": "Operador de Conecta", "x": 10.3, "y": 5.25, "w": 2.3, "h": 0.9, "estilo": "oscuro"},
     ],
     "flechas": [["ex", "ing", "entrevistas"], ["ing", "bc"], ["bc", "mi"], ["mt", "mi"], ["mi", "me"],
                 ["mi", "ui"], ["me", "ui"], ["ui", "us"]],
     "notas": "La idea clave es la separación: la base de conocimiento guarda las reglas, la memoria de trabajo guarda los "
              "hechos del caso actual y el motor de inferencia decide qué reglas aplicar. Así se pueden cambiar las "
              "reglas sin tocar el motor. El módulo de explicación arma la respuesta a cómo llegaste a esto. El ingeniero "
              "del conocimiento traduce lo que sabe el experto, en Conecta un supervisor técnico, a reglas."},

    {"tipo": "filas", "titulo": "Base de reglas de Conecta",
     "subtitulo": "Cinco reglas y tres hechos para razonar paso a paso",
     "filas": [
         ["R1", "SI sin_servicio Y modem_ok ENTONCES falla_externa"],
         ["R2", "SI falla_externa Y vecinos_sin_servicio ENTONCES corte_masivo"],
         ["R3", "SI corte_masivo ENTONCES prioridad_alta"],
         ["R4", "SI corte_masivo ENTONCES avisar_zona"],
         ["R5", "SI lentitud Y wifi_saturado ENTONCES cambiar_canal_wifi"],
         ["Hechos", "sin_servicio · modem_ok · vecinos_sin_servicio"],
     ],
     "ancho_etiqueta": 1.6,
     "notas": "Esta es la base que vamos a usar en los ejemplos y en el laboratorio. Los hechos vienen del reclamo de Ana: "
              "no tiene servicio, el diagnóstico remoto dice que su módem funciona y hay vecinos que también reclaman. "
              "Fíjense que R3 y R4 tienen la misma condición: cuando se cumpla, habrá un conflicto sobre cuál disparar "
              "primero. R5 no se va a usar en este caso, y está bien: no todas las reglas aplican a todos los reclamos."},

    {"tipo": "tabla", "titulo": "Hacia adelante, paso a paso",
     "subtitulo": "De los hechos a todas las conclusiones posibles",
     "encabezados": ["Ciclo", "Aplicables", "Se dispara", "Hecho nuevo"],
     "anchos": [1.4, 3.0, 3.5, 4.0],
     "filas": [
         ["1", "R1", "R1", "falla_externa"],
         ["2", "R2", "R2", "corte_masivo"],
         ["3", "R3, R4", "R3: primera en el orden", "prioridad_alta"],
         ["4", "R4", "R4", "avisar_zona"],
         ["5", "Ninguna con conclusión nueva", "—", "Fin: la memoria no cambia"],
     ],
     "notas": "En cada ciclo el motor busca las reglas cuyas condiciones están en la memoria y cuya conclusión todavía no "
              "conoce. En el ciclo 3 hay dos aplicables, R3 y R4: es un conflicto, y lo resolvemos por orden; otras "
              "estrategias usan prioridad o la regla más específica. Una regla que ya disparó no vuelve a disparar, eso "
              "se llama refracción. Termina cuando ningún ciclo agrega hechos: concluimos prioridad alta y avisar a la zona."},

    {"tipo": "pasos", "titulo": "Hacia atrás, paso a paso",
     "subtitulo": "De la meta prioridad_alta a los hechos que la sostienen",
     "pasos": [
         {"titulo": "Meta", "texto": "¿prioridad_alta? La concluye R3, que pide corte_masivo"},
         {"titulo": "R2", "texto": "¿corte_masivo? Pide falla_externa y vecinos_sin_servicio"},
         {"titulo": "R1", "texto": "¿falla_externa? Pide sin_servicio y modem_ok: son hechos"},
         {"titulo": "Probado", "texto": "vecinos_sin_servicio es un hecho: se cierran R1, R2 y R3"},
     ],
     "alto": 1.4,
     "imagen": "caminos",
     "nota": "Si una submeta no es un hecho y ninguna regla la concluye, el sistema le pregunta al operador.",
     "notas": "Ahora partimos de una hipótesis: ¿este reclamo tiene prioridad alta? Buscamos reglas que la concluyan y sus "
              "condiciones se vuelven submetas, en profundidad, hasta llegar a hechos conocidos. vecinos_sin_servicio "
              "es un hecho, así que R2 se cumple apenas probamos falla_externa con R1. A diferencia del encadenamiento "
              "hacia adelante, nunca exploramos R4 ni R5, porque no sirven para esta meta."},

    {"tipo": "tabla", "titulo": "¿Adelante o atrás?",
     "subtitulo": "La estrategia depende de si partimos de los datos o de una pregunta",
     "encabezados": ["Criterio", "Hacia adelante", "Hacia atrás"],
     "filas": [
         ["Dirección", "De los hechos a las conclusiones", "De la meta a los hechos"],
         ["Guiado por", "Los datos que llegan", "El objetivo que queremos probar"],
         ["Conviene si", "Hay que reaccionar a eventos", "Hay una hipótesis para verificar"],
         ["Costo", "Puede deducir cosas que no hacían falta", "Explora solo lo relevante para la meta"],
         ["En Conecta", "Alertas al llegar datos de la red", "Diagnóstico guiado con preguntas"],
         ["Ejemplos", "CLIPS, Drools", "Prolog, MYCIN"],
     ],
     "notas": "El encadenamiento hacia adelante es natural para monitoreo: llega un evento de la red y queremos saber "
              "todo lo que implica. El encadenamiento hacia atrás es natural para diagnóstico: el operador tiene una "
              "hipótesis y el sistema pregunta solo lo necesario para confirmarla. Muchos motores combinan los dos. "
              "CLIPS y Drools son motores de producción hacia adelante; Prolog y el sistema médico MYCIN razonan hacia atrás."},

    {"tipo": "cajas", "titulo": "Rete: emparejar rápido",
     "subtitulo": "Cómo hace un motor de producción para no comparar todo contra todo en cada ciclo",
     "cajas": [
         {"titulo": "El problema", "items": ["Cada ciclo compara todas las reglas con todos los hechos",
                                            "Con miles de reglas y hechos, el costo explota"]},
         {"titulo": "La idea de Rete", "items": ["Compila las condiciones en una red compartida",
                                                "Guarda las coincidencias parciales entre ciclos",
                                                "Solo procesa los hechos que cambiaron"]},
         {"titulo": "Dónde está", "items": ["CLIPS, el shell clásico de sistemas expertos",
                                           "Drools usa una variante del mismo algoritmo"]},
     ],
     "imagen": "engranajes",
     "notas": "El motor que programamos en el laboratorio recorre todas las reglas en cada ciclo: con cinco reglas está "
              "bien, pero con miles de reglas y de hechos se vuelve lento. El algoritmo Rete, de Charles Forgy, arma una "
              "red con las condiciones de todas las reglas, comparte las condiciones repetidas y guarda en memoria qué "
              "hechos ya cumplen parte de cada regla. Cuando llega un hecho nuevo, solo recorre lo que ese hecho puede "
              "cambiar. Es la base de los shells de sistemas expertos como CLIPS; Drools, el "
              "motor de reglas de negocio de Java, usa una evolución de Rete. A cambio, consume más memoria."},

    {"tipo": "tabla", "titulo": "Verificar la base de reglas",
     "subtitulo": "Anomalías que se buscan antes de poner un sistema experto en producción",
     "encabezados": ["Anomalía", "Qué es", "Ejemplo con las reglas de Conecta"],
     "anchos": [2.4, 4.2, 5.3],
     "filas": [
         ["Redundancia", "Dos reglas dicen lo mismo", "Una copia de R3 con otro nombre"],
         ["Subsunción", "Una regla más general vuelve inútil a otra", "SI corte_masivo Y empresa ENTONCES prioridad_alta"],
         ["Contradicción", "Mismas condiciones, conclusiones incompatibles", "SI corte_masivo ENTONCES prioridad_baja"],
         ["Circularidad", "Una conclusión termina siendo su propia condición", "SI corte_masivo ENTONCES falla_externa"],
         ["Regla muerta", "Su condición nunca se puede cumplir", "Pide tormenta, un hecho que nadie carga"],
         ["Hueco", "Una situación posible sin ninguna regla", "sin_servicio y módem caído: nada se deduce"],
     ],
     "notas": "Una base de reglas también tiene errores, y no los detecta el compilador. La verificación revisa la "
              "estructura: redundancias, reglas subsumidas por otras más generales, contradicciones, ciclos, reglas que "
              "nunca se disparan y huecos de cobertura. Se puede automatizar en buena parte, por ejemplo armando el grafo "
              "de dependencias entre hechos para encontrar ciclos y hechos que nadie produce. La validación, en cambio, "
              "compara las conclusiones con casos ya resueltos por expertos. En el laboratorio, las pruebas con pytest "
              "son una primera validación; en la Entrega 2 les pedimos que revisen estas anomalías en su base."},

    {"tipo": "cajas", "titulo": "Explicar y adquirir",
     "subtitulo": "Dos tareas que definen si un sistema experto se usa o se abandona",
     "lado": "der",
     "cajas": [
         {"titulo": "Explicación", "items": ["¿Cómo? Muestra la cadena de reglas",
                                            "¿Por qué? Dice para qué meta pregunta",
                                            "Permite auditar cada decisión"]},
         {"titulo": "Adquisición del conocimiento", "items": ["Es el cuello de botella clásico",
                                                             "Entrevistas, casos y manuales",
                                                             "Validar reglas con casos resueltos",
                                                             "Inducir reglas con árboles de decisión"]},
     ],
     "imagen": "explorador",
     "notas": "Si el operador de Conecta pregunta cómo llegaste a prioridad alta, el sistema responde con la traza: R1, R2 "
              "y R3 con sus hechos. Si durante un diagnóstico pregunta por qué le pide un dato, responde con la meta que "
              "está intentando probar. La parte difícil es conseguir las reglas: los expertos saben más de lo que pueden "
              "explicar. Por eso se combinan entrevistas, análisis de casos y reglas inducidas de datos, que siempre "
              "valida una persona."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Motor de reglas en Python",
     "notas": "Pasamos al laboratorio. Vamos a escribir el motor nosotros mismos para entender qué hace por dentro "
              "una librería de reglas. Usen el repositorio del grupo y suban el código al terminar."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Un motor de reglas propio para diagnosticar reclamos de Conecta",
     "imagen": "codigo",
     "objetivo": "Programar un motor con encadenamiento hacia adelante y hacia atrás, con traza para explicar.",
     "pasos": ["Escribir la base de reglas como datos",
               "Implementar el encadenamiento hacia adelante",
               "Guardar la traza de reglas disparadas",
               "Implementar el encadenamiento hacia atrás",
               "Probar con tres reclamos distintos en pytest"],
     "herramientas": ["Python", "pytest"],
     "notas": "Las reglas son datos, no código: una lista de tuplas que se puede cargar de un archivo y revisar con un "
              "experto. Primero escribimos el motor hacia adelante y después el de hacia atrás. Como extensión, pueden "
              "mirar CLIPS. Las librerías de Python experta y durable_rules no funcionan con Python 3.14, "
              "la versión con la que se probó el laboratorio: por eso el motor del laboratorio es nuestro."},

    {"tipo": "codigo", "titulo": "Encadenamiento adelante",
     "subtitulo": "Las reglas son datos; el motor las recorre hasta que no hay cambios",
     "archivo": "motor_reglas.py",
     "codigo": r'''REGLAS = [  # (nombre, condiciones, conclusión)
    ("R1", {"sin_servicio", "modem_ok"}, "falla_externa"),
    ("R2", {"falla_externa", "vecinos_sin_servicio"}, "corte_masivo"),
    ("R3", {"corte_masivo"}, "prioridad_alta"),
    ("R4", {"corte_masivo"}, "avisar_zona"),
    ("R5", {"lentitud", "wifi_saturado"}, "cambiar_canal_wifi"),
]

def adelante(hechos, reglas):
    hechos, traza, nuevo = set(hechos), [], True
    while nuevo:                     # hasta que no se agregue nada
        nuevo = False
        for nombre, conds, concl in reglas:
            if conds <= hechos and concl not in hechos:
                hechos.add(concl)
                traza.append(f"{nombre}: {sorted(conds)} -> {concl}")
                nuevo = True
    return hechos, traza

hechos, traza = adelante(
    {"sin_servicio", "modem_ok", "vecinos_sin_servicio"}, REGLAS)
print("\n".join(traza))''',
     "explicacion": ["conds <= hechos: todas se cumplen",
                     "concl not in hechos evita repetir",
                     "Resuelve conflictos por orden",
                     "La traza es la explicación",
                     "Imprime R1, R2, R3 y R4"],
     "notas": "Cada regla es una tupla con nombre, un conjunto de condiciones y una conclusión. La comparación conds menor "
              "o igual que hechos pregunta si el conjunto de condiciones está incluido en los hechos. El motor recorre "
              "las reglas en orden y repite hasta una pasada sin hechos nuevos. La traza que imprime es la cadena R1, R2, "
              "R3, R4: la misma de la tabla paso a paso, y la que mostraríamos al operador como explicación."},

    {"tipo": "codigo", "titulo": "Encadenamiento atrás",
     "subtitulo": "Recursión desde la meta hasta los hechos",
     "archivo": "motor_reglas.py (continuación)",
     "codigo": r'''def atras(meta, hechos, reglas, nivel=0):
    sangria = "  " * nivel
    print(f"{sangria}¿{meta}?")
    if meta in hechos:               # ya es un hecho conocido
        return True
    for nombre, conds, concl in reglas:
        if concl == meta and all(atras(c, hechos, reglas, nivel + 1)
                                 for c in sorted(conds)):
            print(f"{sangria}{meta}: probado con {nombre}")
            return True
    return False                     # ninguna regla lo prueba

hechos = {"sin_servicio", "modem_ok", "vecinos_sin_servicio"}
print(atras("prioridad_alta", hechos, REGLAS))

# ¿prioridad_alta?
#   ¿corte_masivo?
#     ¿falla_externa?
#       ¿modem_ok?
#       ¿sin_servicio?
#     falla_externa: probado con R1
#     ...''',
     "explicacion": ["Una meta es un hecho o se prueba con reglas",
                     "all() exige todas las submetas",
                     "La sangría muestra la profundidad",
                     "Extensión: preguntar al operador"],
     "notas": "La función devuelve verdadero si la meta ya es un hecho o si alguna regla la concluye y todas sus "
              "condiciones se prueban recursivamente. La salida con sangría es el árbol de búsqueda: se ve que nunca "
              "visita R4 ni R5. Como extensión, cuando una submeta no es hecho ni conclusión de ninguna regla, en lugar "
              "de devolver falso pregunten al usuario con input y guarden la respuesta en los hechos."},

    {"tipo": "tarjetas", "titulo": "Avance del TP",
     "subtitulo": "Hoy cierra la Entrega 1 y empieza el camino a la Entrega 2",
     "tarjetas": [
         {"titulo": "Entrega 1, hoy", "items": ["Informe en docs/", "Enlace al repositorio",
                                               "Commits de todo el grupo"]},
         {"titulo": "Entrega 2, semana 6", "items": ["Reglas u ontología", "O una red bayesiana",
                                                    "Modelo base y candidatos"]},
         {"titulo": "Esta semana", "items": ["Listar 10 reglas del dominio", "Anotar la fuente de cada una"]},
     ],
     "nota": "La devolución de la Entrega 1 llega en 7 días; se puede reentregar una vez.",
     "imagen": "equipo_bandera",
     "notas": "La Entrega 2 incluye un componente de conocimiento: reglas, una ontología o una red bayesiana, que veremos "
              "la próxima clase. Para avanzar, cada grupo escribe esta semana diez reglas de su dominio y anota de dónde "
              "sale cada una: una norma, un experto, un manual. En la devolución de la Entrega 1 les vamos a confirmar si "
              "el dominio elegido queda aprobado."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "Con solo sin_servicio y modem_ok, ¿qué deduce el motor hacia adelante?",
     "imagen": "pensando",
     "opciones": ["falla_externa y corte_masivo", "Solo falla_externa", "prioridad_alta", "Nada nuevo"],
     "correcta": 1,
     "notas": "R1 se cumple y agrega falla_externa. R2 necesita además vecinos_sin_servicio, que no es un hecho, así que "
              "no dispara, y sin corte_masivo tampoco disparan R3 ni R4. El motor se detiene con un solo hecho nuevo. "
              "En este caso, Ana tiene un problema en su conexión pero no un corte masivo."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "¿Qué estrategia conviene para diagnosticar haciéndole preguntas al cliente?",
     "imagen": "quiz",
     "opciones": ["Encadenamiento hacia adelante", "Encadenamiento hacia atrás",
                  "Una red semántica sin motor", "Una regresión lineal"],
     "correcta": 1,
     "notas": "Un diagnóstico guiado parte de hipótesis: ¿es un corte masivo?, ¿es el wifi? El encadenamiento hacia atrás "
              "toma cada hipótesis como meta y pregunta solo los datos que necesita para probarla. Hacia adelante "
              "necesitaríamos conocer todos los hechos de antemano. Una red semántica sola no razona, y una regresión no "
              "es una estrategia de inferencia sobre reglas."},

    {"tipo": "cierre", "detalle": "Razonamiento bajo incertidumbre: regla de Bayes y redes bayesianas",
     "notas": "Nuestras reglas suponen certeza: si el módem funciona, la falla es externa. En la realidad, un reclamo de "
              "corte a veces no es una falla de red. La próxima clase vemos cómo razonar con probabilidades usando la "
              "regla de Bayes y redes bayesianas, y armamos una con pgmpy."},
]
