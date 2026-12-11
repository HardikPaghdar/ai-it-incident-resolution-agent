from fastapi.testclient import TestClient
from app.main import app, decisions
client = TestClient(app)

def test_records():
    data=client.get("/api/records").json()
    assert len(data)==3 and data[0]["priority"]=="high"

def test_dashboard():
    assert "Incident Operations" in client.get("/").text

def test_retrieval():
    data=client.post("/api/ask",json={"question":"How should we investigate database connection failures?"}).json()
    assert data["mode"]=="offline_retrieval" and data["sources"]

def test_review():
    decisions.clear()
    url="/api/records/INC-101/review"
    body={"approved":True,"reviewer":"tester"}
    assert client.post(url,json=body).json()["executed"] is False
    assert client.post(url,json=body).status_code==409
    assert client.post("/api/records/missing/review",json=body).status_code==404

def test_no_match():
    assert client.post("/api/ask",json={"question":"xyzzy"}).json()["sources"]==[]
