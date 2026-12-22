REGLAS = [  # (nombre, condiciones, conclusión)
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
print("\n".join(traza))

def atras(meta, hechos, reglas, nivel=0):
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
#     ...
