def test_health_is_public(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_create_and_list_feedback(client):
    payload = {"source": "web", "rating": 5, "comment": "Helpful"}
    created = client.post("/api/feedback", json=payload)
    assert created.status_code == 201
    body = created.json()
    assert body["source"] == "web"
    assert body["rating"] == 5
    assert body["id"] > 0

    listed = client.get("/api/feedback")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

def test_validation_rejects_invalid_rating(client):
    response = client.post("/api/feedback", json={"source": "web", "rating": 8})
    assert response.status_code == 422

def test_limit_is_bounded(client):
    response = client.get("/api/feedback?limit=9999")
    assert response.status_code == 422

def test_summary_aggregates_records(client):
    client.post("/api/feedback", json={"source": "web", "rating": 4})
    client.post("/api/feedback", json={"source": "mobile", "rating": 2})
    response = client.get("/api/analytics/summary")
    assert response.status_code == 200
    assert response.json() == {
        "total_feedback": 2,
        "average_rating": 3.0,
        "ratings": {"2": 1, "4": 1},
    }
