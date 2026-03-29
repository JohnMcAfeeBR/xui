from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_list_clusters() -> None:
    response = client.get("/api/v1/clusters")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 1
    assert "id" in data[0]


def test_drain_and_undrain() -> None:
    drain = client.post("/api/v1/nodes/node-sp-01/drain")
    assert drain.status_code == 200
    assert drain.json()["drained"] is True

    undrain = client.post("/api/v1/nodes/node-sp-01/undrain")
    assert undrain.status_code == 200
    assert undrain.json()["drained"] is False
