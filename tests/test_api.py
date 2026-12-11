from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_home_serves_frontend():
    r = client.get("/")
    assert r.status_code == 200
    assert "text/html" in r.headers["content-type"]


def test_predict_samples():
    for label in ["malignant", "benign"]:
        feats = client.get(f"/sample/{label}").json()["features"]
        r = client.post("/predict", json={"features": feats})
        assert r.status_code == 200
        assert r.json()["prediction"] == label


def test_predict_wrong_length():
    assert client.post("/predict", json={"features": [1.0]}).status_code == 422
