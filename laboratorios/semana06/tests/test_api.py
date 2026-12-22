from fastapi.testclient import TestClient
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
    assert r.status_code == 422
