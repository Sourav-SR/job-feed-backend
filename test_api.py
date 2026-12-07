
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_all_jobs():
    response = client.get("/jobs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_filter_by_city_and_role():
    response = client.get(
        "/jobs",
        params={"city": "Pune", "q": "analyst"}
    )
    assert response.status_code == 200
    jobs = response.json()
    for job in jobs:
        assert job["city"] == "Pune"
        assert "analyst" in job["title"].casefold()

def test_include_non_fresher_jobs():
    response = client.get(
        "/jobs",
        params={"fresher_only": "false"}
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)