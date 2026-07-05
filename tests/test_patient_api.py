"""
test_patient_api.py
--------------------
Payload shape matches what the frontend actually sends:
{ department, patient_id, intake: { age, symptom_tags, vitals }, data: { name } }
"""

from fastapi.testclient import TestClient
from api.server import app

client = TestClient(app)


def _patient_payload(name="Test Patient", department="ER", symptom_tags=None, vitals=None, age=30):
    return {
        "department": department,
        "patient_id": "PT-0000",
        "intake": {"age": age, "symptom_tags": symptom_tags or [], "vitals": vitals or {}},
        "data": {"name": name},
    }


def test_post_patient_registers_and_returns_id():
    response = client.post("/patient", json=_patient_payload(vitals={"heart_rate": 80, "pain_score": 3}))
    assert response.status_code == 201
    assert "patient_id" in response.json()


def test_get_queue_reflects_registered_patient():
    client.post("/patient", json=_patient_payload(symptom_tags=["chest_pain"]))
    response = client.get("/queue")
    assert response.status_code == 200
    assert len(response.json()) >= 1


def test_get_analytics_returns_metrics_shape():
    response = client.get("/analytics")
    assert response.status_code == 200
    assert "average_wait_seconds" in response.json()


def test_put_patient_route_moves_department():
    create = client.post("/patient", json=_patient_payload())
    patient_id = create.json()["patient_id"]
    response = client.put(f"/patient/{patient_id}/route", json={"department": "Radiology"})
    assert response.status_code == 200
    assert response.json()["department"] == "Radiology"