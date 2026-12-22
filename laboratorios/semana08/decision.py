UMBRAL = 0.20  # C_FP / (C_FP + C_FN)

def decidir(r):
    """Devuelve (acción, regla) para un reclamo."""
    if r["tipo"] == "corte" and r["horas_corte"] >= 24:
        return "bonificar_y_visitar", "R1: corte de 24 h o más"
    if r["tipo"] == "facturacion":
        if r["monto_disputa"] > 50_000:
            return "escalar_a_persona", "R2: monto alto en disputa"
        return "responder_asistente", "R3: consulta de facturación"
    if r["p_urgente"] >= UMBRAL:
        return "visita_prioritaria", f"R4: p={r['p_urgente']:.2f}"
    return "diagnostico_remoto", f"R5: p={r['p_urgente']:.2f}"

reclamos = [
    {"tipo": "corte", "horas_corte": 30, "p_urgente": 0.90},
    {"tipo": "facturacion", "monto_disputa": 80_000},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.35},
    {"tipo": "lentitud", "horas_corte": 0, "p_urgente": 0.08},
]
for r in reclamos:
    print(decidir(r))
