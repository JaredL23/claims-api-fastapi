
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_create_and_get_claim():
    payload = {"member_id": "ABC123", "amount": 100.5, "status": "submitted"}
    r = client.post("/claims", json=payload)
    assert r.status_code == 200
    cid = r.json()["id"]
    r2 = client.get(f"/claims/{cid}")
    assert r2.status_code == 200
    body = r2.json()
    assert body["member_id"] == "ABC123"
    assert body["amount"] == 100.5
