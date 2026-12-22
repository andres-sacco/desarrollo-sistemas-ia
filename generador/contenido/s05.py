ARCHIVO = "DSIA_S05_Grafos_de_conocimiento_hibridos_y_RAG"

DIAPOSITIVAS = [
    {"tipo": "portada", "titulo": "Grafos de conocimiento, arquitecturas híbridas y RAG",
     "notas": "Cerramos la unidad 2. Hoy llevamos la red semántica a un grafo de conocimiento que se puede consultar, y "
              "vemos cómo combinar conocimiento explícito con modelos: reglas más aprendizaje, enfoques neuro-simbólicos "
              "y recuperación aumentada con LLMs. En el laboratorio armamos el asistente de Conecta: grafo, recuperación "
              "de procedimientos y un LLM."},

    {"tipo": "tarjetas", "titulo": "Objetivos de la clase",
     "subtitulo": "Del conocimiento explícito al asistente de Conecta",
     "tarjetas": [
         {"titulo": "Grafos", "items": ["Modelar y consultar", "SPARQL y Cypher"]},
         {"titulo": "Construir", "items": ["Del texto al grafo", "Entidades y relaciones"]},
         {"titulo": "Combinar", "items": ["Reglas + ML", "Neuro-simbólico"]},
         {"titulo": "RAG", "items": ["Recuperar y generar", "Guardrails con reglas"]},
     ],
     "nota": "Laboratorio: grafo + recuperación + LLM para el asistente de Conecta.",
     "imagen": "red_personas",
     "notas": "Hoy hay cuatro bloques. Primero los grafos de conocimiento: cómo se modelan y cómo se consultan. Después cómo "
              "se construyen a partir de texto. Luego las arquitecturas híbridas, que combinan reglas, grafos y modelos. "
              "Por último RAG y los guardrails, que son la base del asistente de Conecta y del laboratorio."},

    {"tipo": "diagrama", "titulo": "Un grafo de conocimiento",
     "subtitulo": "Entidades de Conecta unidas por relaciones con nombre",
     "nodos": [
         {"id": "rec", "texto": "Reclamo 9001", "x": 0.7, "y": 2.0, "w": 2.4, "h": 0.8, "estilo": "oscuro"},
         {"id": "ana", "texto": "Cliente: Ana", "x": 5.4, "y": 2.0, "w": 2.4, "h": 0.8},
         {"id": "plan", "texto": "Plan Fibra 300", "x": 10.1, "y": 2.0, "w": 2.4, "h": 0.8},
         {"id": "app", "texto": "Canal: app", "x": 0.7, "y": 3.7, "w": 2.4, "h": 0.8},
         {"id": "bar", "texto": "Barrio Norte", "x": 5.4, "y": 3.7, "w": 2.4, "h": 0.8},
         {"id": "nodo", "texto": "Nodo N12", "x": 10.1, "y": 3.7, "w": 2.4, "h": 0.8},
         {"id": "inc", "texto": "Incidente 4471", "x": 10.1, "y": 5.4, "w": 2.4, "h": 0.8, "estilo": "negro"},
         {"id": "tipo", "texto": "Corte de fibra", "x": 5.4, "y": 5.4, "w": 2.4, "h": 0.8, "estilo": "negro"},
         {"id": "proc", "texto": "Procedimiento P-07", "x": 0.7, "y": 5.4, "w": 2.4, "h": 0.8, "estilo": "celeste"},
     ],
     "flechas": [["rec", "ana", "reportado por"], ["rec", "app", "ingresó por"], ["ana", "plan", "contrató"], ["ana", "bar", "vive en"],
                 ["bar", "nodo", "servido por"], ["nodo", "inc", "tiene"], ["inc", "tipo", "es de tipo"],
                 ["proc", "tipo", "resuelve"]],
     "nota": "Cada arista es una tripleta: (Ana, vive en, Barrio Norte).",
     "notas": "Un grafo de conocimiento es una red semántica a escala, con un esquema y pensada para consultarse. Siguiendo "
              "las aristas respondemos preguntas que en una base relacional requieren varios joins: el reclamo de Ana "
              "viene de un barrio servido por el nodo N12, que tiene un incidente de tipo corte de fibra, y para eso hay "
              "un procedimiento, el P-07. Así, el asistente puede explicarle al operador por qué Ana no tiene servicio y "
              "qué hacer."},

    {"tipo": "tabla", "titulo": "Dos formas de modelar",
     "subtitulo": "RDF y grafos de propiedades representan lo mismo con supuestos distintos",
     "encabezados": ["Aspecto", "RDF", "Grafo de propiedades"],
     "filas": [
         ["Unidad", "Tripleta sujeto–predicado–objeto", "Nodos y aristas con propiedades"],
         ["Identidad", "Una URI global por recurso", "Un identificador interno"],
         ["Esquema", "RDFS y OWL, con inferencia", "Opcional, lo define la aplicación"],
         ["Consulta", "SPARQL", "Cypher; GQL es el estándar ISO"],
         ["Herramientas", "rdflib, Apache Jena, GraphDB", "Neo4j, Memgraph, networkx"],
     ],
     "notas": "RDF viene de la web semántica: cada recurso tiene una URI y los datos de distintas fuentes se pueden unir "
              "porque comparten identificadores y ontologías. El grafo de propiedades viene de las bases de datos: las "
              "aristas pueden tener atributos, como la fecha en que Ana contrató el plan, sin trucos. En Conecta, un "
              "grafo de propiedades en Neo4j sería una opción natural para operación; RDF conviene si hay que integrar "
              "datos con otras organizaciones."},

    {"tipo": "codigo", "titulo": "SPARQL y Cypher",
     "subtitulo": "La misma pregunta: ¿qué clientes están afectados por un incidente abierto?",
     "archivo": "Consultas",
     "codigo": r'''# SPARQL sobre RDF
PREFIX c: <http://conecta.example/kg#>
SELECT ?cliente ?barrio WHERE {
  ?cliente c:viveEn ?barrio .
  ?barrio  c:servidoPor ?nodo .
  ?nodo    c:tieneIncidente ?inc .
  ?inc     c:estado "abierto" .
}

// Cypher sobre un grafo de propiedades
MATCH (c:Cliente)-[:VIVE_EN]->(b:Barrio)
      -[:SERVIDO_POR]->(n:Nodo)-[:TIENE_INCIDENTE]->(i:Incidente)
WHERE i.estado = 'abierto'
RETURN c.nombre, b.nombre''',
     "explicacion": ["Las dos describen un patrón",
                     "SPARQL: tripletas con variables ?x",
                     "Cypher: nodos y flechas en ASCII",
                     "El motor busca todas las coincidencias"],
     "notas": "En SPARQL escribimos tripletas con variables y el motor busca todas las asignaciones que hacen verdaderas "
              "las cuatro a la vez. En Cypher dibujamos el camino con paréntesis para los nodos y flechas para las "
              "relaciones. Las dos consultas devuelven los clientes que viven en un barrio servido por un nodo con un "
              "incidente abierto; con los datos del ejemplo, Ana en Barrio Norte. Probamos la consulta SPARQL con rdflib."},

    {"tipo": "pasos", "titulo": "Del texto al grafo",
     "subtitulo": "Construir conocimiento a partir de los reclamos escritos",
     "pasos": [
         {"titulo": "Entidades", "texto": "Detectar cliente, barrio, equipo y síntoma"},
         {"titulo": "Vincular", "texto": "Unir «B° Norte» con el nodo Barrio Norte"},
         {"titulo": "Relaciones", "texto": "Extraer (Ana, reporta, luz roja del módem)"},
         {"titulo": "Validar", "texto": "Chequear contra el esquema y descartar dudas"},
         {"titulo": "Cargar", "texto": "Insertar las tripletas con su fuente"},
     ],
     "alto": 1.5,
     "nota": "Reclamo: «Sin internet desde ayer en B° Norte, el módem tiene la luz roja»",
     "imagen": "lupa_datos",
     "notas": "El texto de los reclamos tiene conocimiento que no está en ninguna tabla. Primero reconocemos entidades, con "
              "un modelo de NER como los de spaCy o con un LLM. Después las vinculamos con nodos que ya existen: B° Norte "
              "es Barrio Norte. Luego extraemos relaciones, validamos que respeten el esquema, por ejemplo que un síntoma "
              "se asocie a un equipo, y cargamos guardando de qué reclamo salió cada tripleta. Sin validación, el grafo se "
              "llena de errores que después el asistente repite con confianza."},

    {"tipo": "diagrama", "titulo": "Arquitectura de pizarrón",
     "subtitulo": "Varias fuentes de conocimiento colaboran sobre un estado compartido",
     "nodos": [
         {"id": "r", "texto": "Reglas de servicio", "x": 0.8, "y": 1.8, "w": 2.7, "h": 0.9},
         {"id": "m", "texto": "Modelo de prioridad", "x": 3.8, "y": 1.8, "w": 2.7, "h": 0.9},
         {"id": "g", "texto": "Grafo de la red", "x": 6.8, "y": 1.8, "w": 2.7, "h": 0.9},
         {"id": "a", "texto": "Asistente con RAG", "x": 9.8, "y": 1.8, "w": 2.7, "h": 0.9},
         {"id": "p", "texto": "Pizarrón: hechos, hipótesis y decisiones sobre el reclamo", "x": 0.8, "y": 3.6,
          "w": 11.7, "h": 0.9, "estilo": "negro"},
         {"id": "c", "texto": "Control: elige qué fuente actúa ahora", "x": 3.8, "y": 5.3, "w": 5.7, "h": 0.8,
          "estilo": "celeste"},
     ],
     "flechas": [["r", "p"], ["m", "p"], ["g", "p"], ["a", "p"], ["c", "p", "lee el estado"]],
     "nota": "Cada fuente lee el pizarrón y escribe lo que sabe; ninguna llama directamente a las otras.",
     "notas": "La arquitectura de pizarrón viene de los sistemas expertos de los años setenta, como Hearsay-II para "
              "reconocer voz, y sigue siendo útil para sistemas híbridos. El pizarrón guarda el estado del problema: "
              "los hechos del reclamo, las hipótesis y las decisiones parciales. Cada fuente de conocimiento es "
              "independiente: las reglas agregan conclusiones, el modelo agrega una probabilidad, el grafo agrega "
              "contexto de la red y el asistente propone una respuesta. El control decide qué fuente actúa en cada paso "
              "según lo que hay en el pizarrón. Se pueden sumar o cambiar fuentes sin tocar las demás. Los sistemas "
              "multiagente que vemos en la unidad 7 retoman esta idea."},

    {"tipo": "tabla", "titulo": "Arquitecturas híbridas",
     "subtitulo": "Formas de combinar conocimiento explícito y modelos aprendidos",
     "encabezados": ["Patrón", "Cómo combina", "En Conecta"],
     "anchos": [2.9, 4.3, 4.7],
     "filas": [
         ["Reglas antes", "Resuelven los casos claros", "Corte masivo conocido: prioridad alta"],
         ["Reglas después", "Limitan la salida del modelo", "Teleasistencia: nunca prioridad baja"],
         ["Conocimiento como entrada", "El modelo usa atributos del grafo", "Reclamos abiertos en el mismo nodo"],
         ["Modelo y persona", "Se escala lo que el modelo duda", "Confianza baja: decide un operador"],
         ["RAG", "El LLM responde con lo recuperado", "Asistente con procedimientos"],
     ],
     "notas": "Las reglas antes del modelo ahorran cómputo y garantizan el comportamiento en casos conocidos. Las reglas "
              "después actúan como límites que el modelo no puede cruzar, por ejemplo un cliente con un servicio de "
              "teleasistencia nunca queda con prioridad baja. El grafo puede aportar atributos al modelo, como cuántos "
              "reclamos abiertos hay en el mismo nodo, que suele predecir muy bien la prioridad. Los dos últimos patrones "
              "los desarrollamos en la unidad 5 y en esta clase."},

    {"tipo": "cajas", "titulo": "Enfoques neuro-simbólicos",
     "subtitulo": "Unir el aprendizaje de las redes con el razonamiento de la lógica",
     "cajas": [
         {"titulo": "Qué buscan", "items": ["Aprender de datos como una red",
                                           "Razonar y explicar como la lógica"]},
         {"titulo": "Ejemplos", "items": ["Embeddings de grafos para completar enlaces",
                                         "Un LLM que escribe consultas Cypher",
                                         "Restricciones lógicas al entrenar",
                                         "Un LLM que llama a un motor de reglas"]},
     ],
     "imagen": "cerebro",
     "notas": "Las redes neuronales aprenden bien de datos ruidosos pero razonan y explican mal; los sistemas simbólicos "
              "hacen lo contrario. Los enfoques neuro-simbólicos buscan lo mejor de los dos. Un ejemplo: modelos como "
              "TransE aprenden vectores para nodos y relaciones y sugieren aristas faltantes, como un cliente que "
              "probablemente está en un nodo afectado. Otro ejemplo, muy usado hoy: el LLM traduce la pregunta del "
              "operador a una consulta Cypher, y la respuesta sale del grafo, no de la memoria del modelo."},

    {"tipo": "diagrama", "titulo": "El pipeline de RAG",
     "subtitulo": "Recuperación aumentada: el LLM responde con documentos que no memorizó",
     "nodos": [
         {"id": "l1", "texto": "1 Indexar", "x": 0.7, "y": 1.9, "w": 2.6, "h": 0.85, "estilo": "nota", "bold": True},
         {"id": "l2", "texto": "2 Recuperar", "x": 0.7, "y": 3.5, "w": 2.6, "h": 0.85, "estilo": "nota",
          "bold": True},
         {"id": "l3", "texto": "3 Generar", "x": 0.7, "y": 5.1, "w": 2.6, "h": 0.85, "estilo": "nota", "bold": True},
         {"id": "f", "texto": "Fragmentar procedimientos", "x": 3.75, "y": 1.9, "w": 2.6, "h": 0.85},
         {"id": "e", "texto": "Calcular embeddings", "x": 6.8, "y": 1.9, "w": 2.6, "h": 0.85},
         {"id": "ix", "texto": "Índice vectorial", "x": 9.85, "y": 1.9, "w": 2.6, "h": 0.85, "estilo": "negro"},
         {"id": "q", "texto": "Pregunta del operador", "x": 3.75, "y": 3.5, "w": 2.6, "h": 0.85, "estilo": "oscuro"},
         {"id": "qe", "texto": "Embedding de la pregunta", "x": 6.8, "y": 3.5, "w": 2.6, "h": 0.85},
         {"id": "rec", "texto": "Recuperar los k más similares", "x": 9.85, "y": 3.5, "w": 2.6, "h": 0.85},
         {"id": "resp", "texto": "Respuesta con fuentes", "x": 3.75, "y": 5.1, "w": 2.6, "h": 0.85,
          "estilo": "oscuro"},
         {"id": "llm", "texto": "LLM", "x": 6.8, "y": 5.1, "w": 2.6, "h": 0.85, "estilo": "negro"},
         {"id": "pr", "texto": "Prompt con contexto", "x": 9.85, "y": 5.1, "w": 2.6, "h": 0.85},
     ],
     "flechas": [["f", "e"], ["e", "ix"], ["q", "qe"], ["qe", "rec"], ["ix", "rec"], ["rec", "pr"],
                 ["pr", "llm"], ["llm", "resp"]],
     "nota": "Se indexa una vez; se recupera y se genera en cada pregunta.",
     "notas": "RAG, de Lewis y otros en 2020, separa el conocimiento del modelo de lenguaje. Primero indexamos: partimos los "
              "procedimientos en fragmentos, calculamos un embedding por fragmento y los guardamos en un índice vectorial. "
              "Cuando el operador pregunta, calculamos el embedding de la pregunta y recuperamos los fragmentos más "
              "parecidos por similitud coseno. Esos fragmentos van al prompt y el LLM genera la respuesta citándolos. "
              "Si Conecta cambia un procedimiento, se reindexa el documento; no hay que reentrenar nada."},

    {"tipo": "tarjetas", "titulo": "Decisiones de diseño del RAG",
     "subtitulo": "Cada etapa tiene parámetros que cambian la calidad de la respuesta",
     "tarjetas": [
         {"titulo": "Fragmentos", "items": ["Por sección o párrafo", "Con algo de solapamiento"]},
         {"titulo": "Embeddings", "items": ["Modelo multilingüe", "El mismo para textos y preguntas"]},
         {"titulo": "Recuperación", "items": ["k entre 3 y 5", "Híbrida: palabras y vectores",
                                              "Filtros por metadatos"]},
         {"titulo": "Generación", "items": ["Solo con el contexto", "Citar la fuente", "Decir no sé"]},
     ],
     "nota": "Si la recuperación falla, el mejor LLM igual responde mal.",
     "imagen": "enchufe",
     "notas": "Fragmentos muy chicos pierden contexto y muy grandes diluyen la similitud; en procedimientos, cortar por "
              "sección suele funcionar bien. El modelo de embeddings tiene que entender español. La recuperación híbrida "
              "combina búsqueda por palabras, que encuentra códigos como P-07, con búsqueda por vectores, que encuentra "
              "sinónimos. En la unidad 6 vamos a medir por separado la calidad de la recuperación y la fidelidad de la "
              "respuesta."},

    {"tipo": "cajas", "titulo": "Guardrails con reglas",
     "subtitulo": "Barandas deterministas alrededor de un componente que no lo es",
     "lado": "der",
     "cajas": [
         {"titulo": "Antes del LLM", "items": ["Enmascarar DNI, teléfonos y tarjetas",
                                              "Rechazar pedidos fuera de alcance",
                                              "Detectar intentos de inyección"]},
         {"titulo": "Después del LLM", "items": ["Verificar que cite un procedimiento real",
                                                "Prohibir prometer reintegros",
                                                "Si algo falla, escalar a una persona"]},
     ],
     "imagen": "seguridad",
     "notas": "Un LLM puede inventar, filtrar datos o seguir instrucciones escondidas en un documento. Los guardrails basados "
              "en reglas son simples y auditables. En Conecta, antes de llamar al modelo enmascaramos datos personales con "
              "expresiones regulares, que es lo que pide la Ley 25.326 y el requisito de privacidad de la clase 2. Después, "
              "verificamos que el código citado exista en la base y que la respuesta no prometa reintegros; si falla "
              "cualquier control, la respuesta no sale y el caso pasa a un operador."},

    {"tipo": "diagrama", "titulo": "Conecta, versión híbrida",
     "subtitulo": "Todas las piezas de la unidad 2 en un mismo flujo",
     "nodos": [
         {"id": "rc", "texto": "Reclamo", "x": 0.7, "y": 2.1, "w": 1.9, "h": 1.2, "estilo": "oscuro"},
         {"id": "ge", "texto": "Guardrail de entrada", "x": 3.0, "y": 2.1, "w": 2.2, "h": 1.2, "estilo": "negro"},
         {"id": "rs", "texto": "Reglas de servicio", "x": 5.6, "y": 2.1, "w": 2.2, "h": 1.2, "estilo": "negro"},
         {"id": "mp", "texto": "Modelo de prioridad", "x": 8.2, "y": 2.1, "w": 2.0, "h": 1.2},
         {"id": "md", "texto": "Motor de decisión", "x": 10.6, "y": 2.1, "w": 2.0, "h": 1.2, "estilo": "negro"},
         {"id": "dt", "texto": "Reclamos, red y manuales", "x": 0.7, "y": 4.6, "w": 1.9, "h": 1.2,
          "estilo": "celeste"},
         {"id": "kg", "texto": "Grafo y procedimientos", "x": 3.0, "y": 4.6, "w": 2.2, "h": 1.2, "estilo": "celeste"},
         {"id": "rag", "texto": "Asistente RAG", "x": 5.6, "y": 4.6, "w": 2.2, "h": 1.2},
         {"id": "gs", "texto": "Guardrail de salida", "x": 8.2, "y": 4.6, "w": 2.0, "h": 1.2, "estilo": "negro"},
         {"id": "op", "texto": "Operador", "x": 10.6, "y": 4.6, "w": 2.0, "h": 1.2, "estilo": "oscuro"},
     ],
     "flechas": [["rc", "ge"], ["ge", "rs"], ["rs", "mp"], ["mp", "md"], ["md", "op"], ["dt", "kg"],
                 ["kg", "rag"], ["rag", "gs"], ["gs", "op"]],
     "nota": "Reglas para lo seguro, modelo para lo incierto, personas para lo dudoso.",
     "notas": "Así queda Conecta al cerrar la unidad. El reclamo pasa por un guardrail que enmascara datos personales; las "
              "reglas de servicio resuelven los casos claros, como un corte masivo conocido; el modelo estima la prioridad "
              "del resto y el motor de decisión escala los casos dudosos al operador. El operador, a su vez, consulta al "
              "asistente, que responde con el grafo y los procedimientos y pasa por un guardrail de salida. El grafo se alimenta "
              "de los reclamos, los datos de la red y los manuales. En la unidad 3 entrenamos el modelo de prioridad."},

    {"tipo": "separador", "titulo": "Laboratorio", "detalle": "Grafo de conocimiento + recuperación con un LLM",
     "notas": "Pasamos al laboratorio. Vamos a construir una versión mínima del asistente de Conecta que corre en cualquier "
              "máquina, con o sin acceso a un LLM. Al final, comparen en grupo qué procedimientos recupera cada consulta."},

    {"tipo": "laboratorio", "titulo": "Laboratorio",
     "subtitulo": "Un asistente mínimo que combina grafo, recuperación y LLM",
     "imagen": "busqueda",
     "objetivo": "Responder preguntas de operadores con el grafo de Conecta, sus procedimientos y un LLM.",
     "pasos": ["Cargar las tripletas en un grafo",
               "Extraer el contexto de un cliente",
               "Recuperar procedimientos con TF-IDF",
               "Armar el prompt y llamar al LLM",
               "Agregar un guardrail de salida"],
     "herramientas": ["networkx", "scikit-learn", "requests", "LLM"],
     "notas": "El código está pensado para no depender de un proveedor. Si no configuran ningún LLM, el programa imprime el "
              "prompt completo, que ya permite revisar si el contexto es el correcto. Si tienen acceso a una API compatible "
              "con chat completions, en la nube o local con herramientas como Ollama, configuran tres variables de entorno. "
              "Como mejora, reemplacen TF-IDF por embeddings de sentence-transformers y comparen qué recupera cada uno. "
              "El código completo está en laboratorios/semana04. Si el tiempo no alcanza, hagan en clase el grafo y el "
              "recuperador, y dejen la llamada al LLM y el guardrail de tarea."},

    {"tipo": "codigo", "titulo": "El grafo en networkx",
     "subtitulo": "Tripletas como aristas y contexto a pocos saltos del cliente",
     "archivo": "asistente.py",
     "codigo": r'''import networkx as nx

TRIPLETAS = [
    ("Ana", "vive_en", "Barrio Norte"),
    ("Barrio Norte", "servido_por", "Nodo N12"),
    ("Nodo N12", "tiene_incidente", "INC-4471"),
    ("INC-4471", "es_de_tipo", "corte de fibra"),
    ("P-07", "resuelve", "corte de fibra"),
    ("Luis", "vive_en", "Barrio Sur"),
    ("Barrio Sur", "servido_por", "Nodo S03"),
]
G = nx.DiGraph()
for s, p, o in TRIPLETAS:
    G.add_edge(s, o, rel=p)

def contexto_cliente(cliente, saltos=3):
    """Hechos que salen de nodos a hasta `saltos` aristas del cliente."""
    cerca = nx.single_source_shortest_path_length(G, cliente, saltos)
    return [f"{s} {d['rel']} {o}"
            for s, o, d in G.edges(data=True) if s in cerca]

print(contexto_cliente("Ana"))''',
     "explicacion": ["La relación va como atributo",
                     "Busca nodos a 3 saltos o menos",
                     "Devuelve hechos en texto",
                     "Luis y su barrio quedan afuera"],
     "notas": "Cada tripleta se guarda como una arista dirigida con la relación como atributo. La función busca los nodos "
              "alcanzables desde el cliente en hasta tres saltos y devuelve, en texto, las aristas que salen de ellos. "
              "Para Ana obtenemos cuatro hechos: barrio, nodo, incidente y tipo de incidente. Los datos de Luis no "
              "aparecen: el grafo filtra el contexto y evita mandar al LLM información de otros clientes."},

    {"tipo": "codigo", "titulo": "Recuperar procedimientos",
     "subtitulo": "TF-IDF y similitud coseno como primera versión del recuperador",
     "archivo": "asistente.py (continuación)",
     "codigo": r'''from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

PROCEDIMIENTOS = {
    "P-07": "Corte de fibra en un nodo: informar la demora estimada, "
            "no enviar técnico al domicilio y abrir un aviso masivo.",
    "P-12": "Lentitud por wifi: revisar canal y banda, sugerir 5 GHz "
            "y reiniciar el módem.",
    "P-21": "Factura duplicada: validar los pagos y emitir una nota "
            "de crédito.",
}
ids = list(PROCEDIMIENTOS)
vec = TfidfVectorizer()
X = vec.fit_transform(PROCEDIMIENTOS.values())

def recuperar(consulta, k=2):
    sim = cosine_similarity(vec.transform([consulta]), X)[0]
    mejores = sim.argsort()[::-1][:k]
    return [(ids[i], round(float(sim[i]), 2)) for i in mejores]

print(recuperar("cliente sin servicio por un corte de fibra en el nodo"))''',
     "explicacion": ["Un vector por procedimiento",
                     "Coseno entre consulta y textos",
                     "Devuelve los k más parecidos",
                     "Imprime P-07 con 0,53"],
     "notas": "TF-IDF representa cada texto por sus palabras, pesadas según qué tan específicas son. No entiende "
              "sinónimos, pero no necesita GPU ni descargas y es una buena línea base. La consulta de ejemplo recupera "
              "P-07 con similitud 0,53 y, muy por detrás, P-12. Con sentence-transformers el cambio es reemplazar el "
              "vectorizador por un modelo de embeddings; la función recuperar queda igual."},

    {"tipo": "filas", "titulo": "El prompt con contexto",
     "subtitulo": "Lo que recibe el LLM cuando un operador pregunta por Ana",
     "filas": [
         ["Instrucción", "Respondé solo con este contexto y citá el procedimiento"],
         ["Límite", "Si no alcanza, decí que no sabés"],
         ["Grafo", "Ana vive_en Barrio Norte · Nodo N12 tiene_incidente INC-4471 · …"],
         ["Documentos", "[P-07] Corte de fibra en un nodo: informar la demora estimada…"],
         ["Pregunta", "¿Qué le digo a Ana? Reclama porque no tiene servicio."],
     ],
     "ancho_etiqueta": 2.3,
     "notas": "Este es el prompt que arma el código de la próxima diapositiva. Fíjense que la pregunta sola no menciona la "
              "fibra: por eso, para recuperar, concatenamos la pregunta con los hechos del grafo, que sí dicen corte de "
              "fibra. Esa es la ventaja de combinar grafo y RAG. La instrucción de decir no sé reduce las invenciones, pero "
              "no las elimina: por eso además ponemos un guardrail de salida."},

    {"tipo": "codigo", "titulo": "Generar con cualquier LLM",
     "subtitulo": "Una API compatible con chat completions, configurada por variables de entorno",
     "archivo": "asistente.py (continuación)",
     "codigo": r'''import os
import requests
def armar_prompt(pregunta, hechos, procs):
    docs = [f"[{i}] {PROCEDIMIENTOS[i]}" for i, _ in procs]
    return ("Respondé solo con este contexto y citá el procedimiento. "
            "Si no alcanza, decí que no sabés.\n\nContexto:\n"
            + "\n".join(hechos + docs) + f"\n\nPregunta: {pregunta}")

def generar(prompt):
    """Cualquier API compatible con /chat/completions, nube o local."""
    r = requests.post(os.environ["LLM_URL"], timeout=60,
        headers={"Authorization": f"Bearer {os.getenv('LLM_KEY', '')}"},
        json={"model": os.environ["LLM_MODEL"],
              "messages": [{"role": "user", "content": prompt}]})
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

pregunta = "¿Qué le digo a Ana? Reclama porque no tiene servicio."
hechos = contexto_cliente("Ana")
procs = recuperar(pregunta + " " + " ".join(hechos))
prompt = armar_prompt(pregunta, hechos, procs)
print(generar(prompt) if "LLM_URL" in os.environ else prompt)''',
     "explicacion": ["LLM_URL, LLM_KEY y LLM_MODEL",
                     "Sin LLM_URL imprime el prompt",
                     "La clave nunca va en el código",
                     "Extensión: verificar que cite P-07"],
     "notas": "La función generar envía el prompt a cualquier servicio que implemente el formato de chat completions, que "
              "ofrecen muchos proveedores y servidores locales; solo cambian las tres variables de entorno. La clave se lee "
              "del entorno y nunca se sube al repositorio. Para el guardrail de salida, busquen en la respuesta los códigos "
              "entre corchetes y verifiquen que estén en PROCEDIMIENTOS; si no, devuelvan derivar a un operador."},

    {"tipo": "filas", "titulo": "Acceso a un LLM",
     "subtitulo": "Tres formas de correr el laboratorio y el TP, sin que nadie quede afuera",
     "ancho_etiqueta": 2.8,
     "filas": [
         ["Clave de la cátedra", "Una clave por grupo, con tope de gasto mensual, en LLM_KEY"],
         ["Modelo local", "Ollama con un modelo chico; LLM_URL a localhost:11434/v1/chat/completions"],
         ["Sin LLM", "El programa imprime el prompt: alcanza para evaluar el recuperador"],
         ["Nunca", "Subir la clave al repositorio o pegarla en el código"],
     ],
     "notas": "Antes de esta clase, la cátedra define cuál de las tres opciones ofrece. La más simple es una clave por "
              "grupo con un tope de gasto, que se configura en la variable de entorno LLM_KEY. La alternativa sin costo "
              "es un modelo local con Ollama: un modelo de unos 3.000 millones de parámetros corre en una notebook con "
              "8 GB de memoria, más lento pero suficiente para el laboratorio. Ollama expone la misma interfaz de chat "
              "completions, así que el código no cambia. Si ninguna de las dos está disponible, el programa imprime el "
              "prompt, y con eso se puede evaluar el recuperador, que es lo que más pesa en la calidad del RAG. Las "
              "claves van en variables de entorno o en un archivo .env que está en el .gitignore."},

    {"tipo": "tarjetas", "titulo": "Avance del TP",
     "subtitulo": "Cerramos la unidad 2: el componente de conocimiento ya puede estar en el repositorio",
     "tarjetas": [
         {"titulo": "Conocimiento", "items": ["Reglas, ontología o red bayesiana", "Con pruebas automáticas"]},
         {"titulo": "Datos y modelos", "items": ["Pipeline sin fuga de datos", "Base y tres candidatos"]},
         {"titulo": "Registro", "items": ["Experimentos en MLflow", "Informe corto de resultados"]},
     ],
     "nota": "Entrega 2: semana 6 · 20% del trabajo práctico.",
     "imagen": "premio",
     "notas": "La Entrega 2 combina las unidades 2 y 3. La parte de conocimiento ya la pueden cerrar: reglas, ontología o red "
              "bayesiana, con pruebas que muestren que razona bien en casos conocidos. Si su dominio tiene documentos, "
              "un RAG puede sumarse como extra, pero no reemplaza al componente de conocimiento. Las próximas dos clases "
              "cubren el pipeline de datos, los modelos candidatos y MLflow."},

    {"tipo": "pregunta", "numero": 1,
     "pregunta": "En un RAG, ¿para qué se calculan embeddings de los fragmentos?",
     "imagen": "pensando",
     "opciones": ["Para entrenar el LLM desde cero", "Para buscar fragmentos parecidos a la pregunta",
                  "Para acortar el prompt", "Para cifrar los documentos"],
     "correcta": 1,
     "notas": "Los embeddings ubican textos con significado parecido cerca en un espacio vectorial; así, la pregunta del "
              "operador encuentra los fragmentos más relevantes por similitud coseno. En RAG el LLM no se entrena: recibe "
              "el conocimiento en el prompt. Los embeddings no acortan el prompt, porque al LLM le pasamos el texto de los "
              "fragmentos, y tampoco cifran nada."},

    {"tipo": "pregunta", "numero": 2,
     "pregunta": "El asistente promete un reintegro que no existe. ¿Qué lo previene mejor?",
     "imagen": "quiz",
     "opciones": ["Un LLM más grande", "Subir la temperatura",
                  "Un guardrail de salida con reglas", "Agregar más fragmentos al prompt"],
     "correcta": 2,
     "notas": "Un guardrail de salida es determinista: revisa cada respuesta y bloquea las que prometen reintegros o citan "
              "procedimientos inexistentes, sin importar qué haya generado el modelo. Un modelo más grande se equivoca "
              "menos, pero no garantiza nada. Subir la temperatura aumenta la variabilidad y empeora el problema, y más "
              "fragmentos pueden agregar ruido."},

    {"tipo": "cierre", "detalle": "Pipelines de datos e ingeniería de características",
     "notas": "Empezamos la unidad 3, aprendizaje automático aplicado. La próxima clase construimos un pipeline con "
              "scikit-learn para preparar los datos de reclamos sin fuga de datos y diseñamos las características del "
              "modelo de prioridad de Conecta. Es la base de la parte de datos de la Entrega 2."},
]
