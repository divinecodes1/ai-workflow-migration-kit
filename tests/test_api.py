from fastapi.testclient import TestClient

from ai_migration_platform.main import create_app


client = TestClient(create_app())


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_prompt_audit_endpoint():
    response = client.post(
        "/v1/prompts/audit",
        json={
            "id": "p1",
            "title": "Portable",
            "owner": "Ops",
            "use_case": "summary",
            "expected_output": "3 bullets",
            "tags": [],
            "content": "Role: A. Context: B. Task: C. Constraints: under 100 words. Output: 3 bullets.",
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "PASS"
