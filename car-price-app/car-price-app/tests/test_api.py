from fastapi.testclient import TestClient
from api.main import app

def test_all():
    with TestClient(app) as c:
        assert c.get("/health").json()["status"] == "ready"
        assert len(c.get("/options").json()["cars"]) == 6
        ok = c.post("/predict", json={"model": "Civic", "year": 2014, "km": 85000, "fuel": "Petrol"})
        assert ok.status_code == 200 and ok.json()["estimate_pkr"] > 500000
        assert c.post("/predict", json={"model": "Nope", "year": 2014, "km": 1, "fuel": "Petrol"}).status_code == 422
        assert c.post("/predict", json={"model": "Civic", "year": 1900, "km": 1, "fuel": "Petrol"}).status_code == 422
